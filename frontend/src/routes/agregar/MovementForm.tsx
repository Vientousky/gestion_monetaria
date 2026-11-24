import { For, Show } from "solid-js";
import styles from "./style.module.css";

type InputProps = {
	name: string;
	value: string;
	type: string;
	formItem: boolean;
	autoSetDate?: boolean;
};

const inputItem: InputProps[] = [
	{
		name: "amount",
		value: "monto",
		type: "number",
		formItem: false,
	},
	{
		name: "name",
		value: "nombre",
		type: "string",
		formItem: false,
	},
	{
		name: "description",
		value: "descripción",
		type: "text",
		formItem: true,
	},
	{
		name: "movement_date",
		value: "fecha",
		type: "date",
		formItem: false,
		autoSetDate: true,
	},
];

export default function MovementForm(props: { category: string | null }) {
	const today = new Date().toLocaleDateString("en-CA");
	const className = [
		styles.movementForm,
		{
			[styles.formView]: !props.category,
		},
	];

	return (
		<section class={className}>
			<For each={inputItem}>
				{(item) => (
					<div class={styles.containInput}>
						<label for={item.name}>{item.value}</label>

						<Show when={!item.formItem} fallback={<textarea id={item.name} />}>
							<input
								type={item.type}
								id={item.name}
								value={item.type == "date" ? today : undefined}
							/>
						</Show>
					</div>
				)}
			</For>

			<button type="submit">Agregar</button>
		</section>
	);
}
