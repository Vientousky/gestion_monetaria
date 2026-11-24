import type { CategoryProps, FiltersCategory } from "../type/category";
import type { Classify } from "../type/classify";
import { API } from "./client";

function toQuery(filter: object) {
	const params = new URLSearchParams();

	for (const [clave, valor] of Object.entries(filter)) {
		if (valor !== undefined && valor !== "") params.set(clave, String(valor));
	}

	const qs = params.toString();
	return qs ? `?${qs}` : "";
}

// ----------------------------------------------- \\
// PETICIONES PARA EL BACKEND DE GESTION MONETARIA \\
//          SECCION PRIMERA: CATEGORIA             \\
// ----------------------------------------------- \\

export function getCategories({ type }: FiltersCategory) {
	const qs = toQuery({
		type,
	});

	return API<CategoryProps[]>(`/categoria${qs}`);
}

export function getCategory(id: number) {
	return API<CategoryProps>(`/categoria/${id}`);
}

export function createCategory(data: Omit<CategoryProps, "id">) {
	return API<CategoryProps>(`/categoria/`, {
		method: "POST",
		body: JSON.stringify(data),
	});
}

export function updateCategory(
	id: number,
	data: Partial<Omit<CategoryProps, "id">>,
) {
	return API<void>(`/categoria/${id}`, {
		method: "PATCH",
		body: JSON.stringify(data),
	});
}

export function deleteCategory(id: number) {
	return API<void>(`/categoria/${id}`, {
		method: "DELETE",
	});
}
