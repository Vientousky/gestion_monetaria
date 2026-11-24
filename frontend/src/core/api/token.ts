export const API_URL = import.meta.env.VITE_API_URL;
export const API_KEY = import.meta.env.VITE_API_URL;

export const getStoredToken = (): string | null =>
	localStorage.getItem(API_KEY);

export const setToken = (token: string): void =>
	localStorage.setItem(API_KEY, token);

let pending: Promise<string> | null = null;

export function ensureToken(): Promise<string> {
	const saved = getStoredToken();

	if (saved) return Promise.resolve(saved);

	// se guarda en una promesa para que varias peticiones simultaneas
	// no se crean varios usuario en la primera visita.
	pending ??= fetch(`${API_URL}/auth/anonymous`, { method: "POST" })
		.then((res) => {
			if (!res.ok) throw new Error("No se pudo crear el usuario");
			return res.json() as Promise<{ access_token: string }>;
		})
		.then(({ access_token }) => {
			setToken(access_token);
			return access_token;
		})
		.finally(() => {
			pending = null;
		});

	return pending;
}
