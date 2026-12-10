import { API_BASE_URL } from "./config.js";

export async function apiRequest(endpoint, options = {}) {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
        ...options,
        headers: {
            "Content-Type": "application/json",
            ...options.headers
        }
    });

    if (!response.ok) {
        const error = await response.json().catch(() => ({}));
        throw new Error(error.detail || `HTTP Error: ${response.status}`);
    }

    if (response.status === 204) {
        return null;
    }

    return response.json();
}