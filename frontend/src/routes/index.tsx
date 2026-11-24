import { createMemo, createSignal, For, Loading } from "solid-js";
import { getMovementBalance, getMovements } from "../core/api/movement";

export default function Home() {
	const today = new Date();

	const [year, setYear] = createSignal(today.getFullYear());
	const [month, setMonth] = createSignal(today.getMonth() + 1);

	const balance = createMemo(() => getMovementBalance());
	const movements = createMemo(() =>
		getMovements({
			year: year(),
			month: month(),
		}),
	);

	const butToday = createMemo(() => {
		const members = Object.groupBy(movements(), (m) => m.date.slice(8, 10));
		return Object.entries(members)
			.map(([today, list]) => ({ today: Number(today), list }))
			.sort((a, b) => b.today - a.today);
	});

	return (
		<main class={styles.wrapperHome}>
			<Loading fallback={<p>Cargando...</p>}>
				<Header />

				<For each={butToday()} fallback={<p>Sin gastos en este mes</p>}>
					{(members) => (
						<section>
							<h3>{members().today}</h3>
							<For each={members().list}>
								{(m) => (
									<p>
										{m().name} - {m().amount}
									</p>
								)}
							</For>
						</section>
					)}
				</For>
			</Loading>
		</main>
	);
}

//---------
// CABECERA
//---------

function Header() {
	const [Balance] = createSignal([
		{ name: "Gastos", event: balance().all_expenses },
		{ name: "Ingresos", event: balance().all_incomes },
		{ name: "Balance", event: balance().balance },
	]);

	return (
		<header>
			<button>
				<span>año</span>
				<span> - </span>
				<span>mes</span>
			</button>

			<section>
				<For each={Balance()} fallback={"Hola"}>
					{(item) => {
						<div>
							<span>{item.name}</span>
							<span>{item.event}</span>
						</div>;
					}}
				</For>
			</section>
		</header>
	);
}
