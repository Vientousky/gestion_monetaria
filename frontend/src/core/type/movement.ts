import type { Classify } from "./classify";

export interface FiltersMovement {
	type?: Classify;
	search?: string;
	page?: string;
	category?: string;
	year?: number;
	month?: number; //12
}

export interface MovementBalance {
	all_incomes: string;
	all_expenses: string;
	balance: string;
}

export interface MovementProps {
	id: number;
	name: string;
	description: string;
	amount: string;
	movement_date: string;
    category_id?:number
}
