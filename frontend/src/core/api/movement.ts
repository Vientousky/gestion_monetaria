import type {
	FiltersMovement,
	MovementBalance,
	MovementProps,
} from "../type/movement";
import { API } from "./client";

function toQuery(filter: object) {
	const params = new URLSearchParams();

	for (const [clave, valor] of Object.entries(filter)) {
		if (valor !== undefined && valor !== "") params.set(clave, String(valor));
	}

	const qs = params.toString();
	return qs ? `?${qs}` : "";
}

// -----------------------------------------------
// PETICIONES PARA EL BACKEND DE GESTION MONETARIA
// -----------------------------------------------

export function getMovementBalance() {
	return API<MovementBalance>("/movimiento/balance");
}

export function getMovements({
	type,
	search,
	category,
	page,
	month,
	year,
}: FiltersMovement = {}) {
	const mm = String(month).padStart(2, "0");
	const lastDay =
		month && year ? new Date(year, month, 0).getDate() : undefined;

	const qs = toQuery({
		type,
		search,
		category,
		page,
		date_from: month && year ? `${year}-${mm}-01` : undefined,
		date_to: month && year ? `${year}-${mm}-${lastDay}` : undefined,
	});

	return API<MovementProps[]>(`/movimiento${qs}`);
}

export function getMovement(id: number) {
	return API<MovementProps>(`/movimiento/${id}`);
}

export function createMovement(data: Omit<MovementProps, "id">) {
	return API<MovementProps>("/movimiento", {
		method: "POST",
		body: JSON.stringify(data),
	});
}

export function updateMovement(
	id: number,
	data: Partial<Omit<MovementProps, "id">>,
) {
	return API<MovementProps>(`/movimiento/${id}`, {
		method: "PATCH",
		body: JSON.stringify(data),
	});
}

export function deleteMovement(id: number) {
	return API<void>(`/movimiento/${id}`, {
		method: "DELETE",
	});
}
