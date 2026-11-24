import { API_URL, ensureToken } from "./token";

export class APIError extends Error {
	constructor(
		public status: number,
		message: string,
	) {
		super(message);
	}
}

export async function API<T>(path: string, init: RequestInit = {}): Promise<T> {
	const token = await ensureToken();

	const res = await fetch(`${API_URL}${path}`, {
		...init,
		headers: {
			"Content-Type": "application/json",
			Authorization: `Bearer ${token}`,
			...init.headers,
		},
	});

	if (!res.ok) throw new APIError(res.status, await res.text());

	return res.status === 204 ? (undefined as T) : ((await res.json()) as T);
}
