import { Title } from "@solidjs/meta";
import { Loading } from "solid-js";
import { Router } from "./router";
import "./styles/global.css";

export default function App() {
	return (
		<Router>
			{(props) => (
				<>
					<Title>Solid App</Title>
					<Loading fallback={<main>Loading…</main>}>{props.children}</Loading>
				</>
			)}
		</Router>
	);
}

import { createMemo, createSignal, Loading } from "solid-js";
import { getCategories } from "../../core/api/category";
import { createMovement } from "../../core/api/movement";
import type { Classify } from "../../core/type/classify";
import CategoryList from "./CategoryList";
import CategoryTabs from "./CategoryTabs";
import MovementForm from "./MovementForm";

export default function Agregar() {
	const [categoryType, setCategoryType] = createSignal<Classify>("income");
	const [category, setCategory] = createSignal<string | null>(null);
	const [page, setPage] = createSignal(0);

	const categories = createMemo(() => getCategories({ type: categoryType() }));

	async function handleSubmit(e: SubmitEvent) {
		e.preventDefault();

		if (category() === null) return;

		const form_el = e.currentTarget as HTMLFormElement;
		const form = new FormData(form_el);

		await createMovement({
			amount: String(form.get("amount")),
			name: String(form.get("name")),
			description: String(form.get("description") ?? ""),
			movement_date: String(form.get("movement_data")),
			category_id: Number(category()),
		});

		setCategory(null);
		form_el.reset();
	}

	const tabs = [
		{
			name: "Gasto",
			handleClick: () => {
				setCategoryType("expense");
				setCategory(null);
				setPage(0);
			},
		},
		{
			name: "Ingreso",
			handleClick: () => {
				setCategoryType("income");
				setCategory(null);
				setPage(1);
			},
		},
	];

	return (
		<form onSubmit={handleSubmit}>
			<CategoryTabs tab={tabs} activeIndex={page()} setActiveIndex={setPage} />

			<Loading fallback="cargando categoria">
				<CategoryList
					categoryList={categories}
					category={category()}
					onCategoryChange={setCategory}
				/>
			</Loading>

			<MovementForm category={category()} />
		</form>
	);
}
