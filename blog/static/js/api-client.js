/**
 * API Client для работы с Django REST Framework API
 */
class ApiClient {
    constructor(baseUrl = '/api/') {
        this.baseUrl = baseUrl;
        this.csrfToken = this.getCsrfToken();
    }

    /**
     * Получить CSRF токен из cookies
     */
    getCsrfToken() {
        const name = 'csrftoken';
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }

    /**
     * Выполнить HTTP запрос
     */
    async request(endpoint, options = {}) {
        const url = `${this.baseUrl}${endpoint}`;
        const config = {
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': this.csrfToken,
            },
            ...options
        };

        try {
            const response = await fetch(url, config);
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return await response.json();
        } catch (error) {
            console.error('API request failed:', error);
            throw error;
        }
    }

    // Методы для работы с событиями
    async getEvents(params = {}) {
        const queryString = new URLSearchParams(params).toString();
        return this.request(`events/${queryString ? '?' + queryString : ''}`);
    }

    async getEvent(id) {
        return this.request(`events/${id}/`);
    }

    async getUpcomingEvents() {
        return this.request('events/upcoming/');
    }

    async getTodayEvents() {
        return this.request('events/today/');
    }

    async getThisWeekEvents() {
        return this.request('events/this_week/');
    }

    async createEvent(eventData) {
        return this.request('events/', {
            method: 'POST',
            body: JSON.stringify(eventData)
        });
    }

    async updateEvent(id, eventData) {
        return this.request(`events/${id}/`, {
            method: 'PUT',
            body: JSON.stringify(eventData)
        });
    }

    async deleteEvent(id) {
        return this.request(`events/${id}/`, {
            method: 'DELETE'
        });
    }

    // Методы для работы с новостями
    async getNews(params = {}) {
        const queryString = new URLSearchParams(params).toString();
        return this.request(`news/${queryString ? '?' + queryString : ''}`);
    }

    async getNewsItem(id) {
        return this.request(`news/${id}/`);
    }

    async getPublishedNews() {
        return this.request('news/published/');
    }

    async getRecentNews(limit = 5) {
        return this.request(`news/recent/?limit=${limit}`);
    }

    async createNews(newsData) {
        return this.request('news/', {
            method: 'POST',
            body: JSON.stringify(newsData)
        });
    }

    // Методы для работы с площадками
    async getVenues(params = {}) {
        const queryString = new URLSearchParams(params).toString();
        return this.request(`venues/${queryString ? '?' + queryString : ''}`);
    }

    async getVenue(id) {
        return this.request(`venues/${id}/`);
    }

    // Методы для работы с коллективами
    async getEnsembles(params = {}) {
        const queryString = new URLSearchParams(params).toString();
        return this.request(`ensembles/${queryString ? '?' + queryString : ''}`);
    }

    async getEnsemble(id) {
        return this.request(`ensembles/${id}/`);
    }

    // Методы для работы с пользователями
    async getCurrentUser() {
        return this.request('users/me/');
    }

    async getUsers(params = {}) {
        const queryString = new URLSearchParams(params).toString();
        return this.request(`users/${queryString ? '?' + queryString : ''}`);
    }
}

// Создаем глобальный экземпляр API клиента
window.apiClient = new ApiClient();

/**
 * Утилиты для работы с API
 */
class ApiUtils {
    /**
     * Отобразить события на странице
     */
    static async displayEvents(containerId, endpoint = 'upcoming') {
        const container = document.getElementById(containerId);
        if (!container) return;

        try {
            const events = await window.apiClient[`get${endpoint.charAt(0).toUpperCase() + endpoint.slice(1)}Events`]();
            
            container.innerHTML = events.results ? events.results.map(event => `
                <div class="event-card">
                    <h3>${event.name}</h3>
                    <p><strong>Дата:</strong> ${event.date}</p>
                    <p><strong>Время:</strong> ${event.time}</p>
                    <p><strong>Категория:</strong> ${event.category}</p>
                    <p>${event.description}</p>
                    ${event.venue ? `<p><strong>Место:</strong> ${event.venue.name}</p>` : ''}
                </div>
            `).join('') : 'События не найдены';
        } catch (error) {
            container.innerHTML = '<p>Ошибка загрузки событий</p>';
        }
    }

    /**
     * Отобразить новости на странице
     */
    static async displayNews(containerId, limit = 5) {
        const container = document.getElementById(containerId);
        if (!container) return;

        try {
            const news = await window.apiClient.getRecentNews(limit);
            
            container.innerHTML = news.results ? news.results.map(item => `
                <div class="news-card">
                    <h3>${item.title}</h3>
                    <p><strong>Категория:</strong> ${item.category}</p>
                    <p>${item.excerpt || item.content.substring(0, 200)}...</p>
                    <p><small>Опубликовано: ${item.published_at}</small></p>
                </div>
            `).join('') : 'Новости не найдены';
        } catch (error) {
            container.innerHTML = '<p>Ошибка загрузки новостей</p>';
        }
    }

    /**
     * Создать форму для добавления события
     */
    static createEventForm(containerId) {
        const container = document.getElementById(containerId);
        if (!container) return;

        container.innerHTML = `
            <form id="eventForm" class="api-form">
                <h3>Добавить новое событие</h3>
                <div class="form-group">
                    <label for="eventName">Название события:</label>
                    <input type="text" id="eventName" name="name" required>
                </div>
                <div class="form-group">
                    <label for="eventCategory">Категория:</label>
                    <select id="eventCategory" name="category" required>
                        <option value="концерт">Концерт</option>
                        <option value="спектакль">Спектакль</option>
                        <option value="опера">Опера</option>
                        <option value="форум">Форум</option>
                    </select>
                </div>
                <div class="form-group">
                    <label for="eventDate">Дата:</label>
                    <input type="date" id="eventDate" name="date" required>
                </div>
                <div class="form-group">
                    <label for="eventTime">Время:</label>
                    <input type="time" id="eventTime" name="time" required>
                </div>
                <div class="form-group">
                    <label for="eventPrice">Цена:</label>
                    <input type="text" id="eventPrice" name="price" required>
                </div>
                <div class="form-group">
                    <label for="eventDescription">Описание:</label>
                    <textarea id="eventDescription" name="description" required></textarea>
                </div>
                <button type="submit">Создать событие</button>
            </form>
        `;

        // Обработчик отправки формы
        document.getElementById('eventForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(e.target);
            const eventData = Object.fromEntries(formData.entries());
            
            try {
                await window.apiClient.createEvent(eventData);
                alert('Событие успешно создано!');
                e.target.reset();
            } catch (error) {
                alert('Ошибка при создании события');
            }
        });
    }
}

// Экспортируем утилиты в глобальную область
window.ApiUtils = ApiUtils;
