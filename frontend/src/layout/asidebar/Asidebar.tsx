import {
	BookPlus,
	ChartPie,
	ChevronRight,
	House,
	PiggyBank,
} from "@lucide/solid";
import { type Accessor, createSignal } from "solid-js";
import AsidebarAction from "./AsidebarAction";
import AsidebarPath from "./AsidebarPath";
import styles from "./index.module.css";

export default function Asidebar() {
	const [asidebarCollapsed, setAsidebarCollapsed] = createSignal(false);

	//RUTA DE NAVEGACIÒN
	const asidebarNavLinks = [
		{ icon: House, title: "Inicio", path: "/" },
		{ icon: ChartPie, title: "Gráfico", path: "/" },
		{ icon: BookPlus, title: "Agregar", path: "/" },
	];

	//CLASES ASIDEBAR
	const classAside = [
		styles.asidebar,
		{
			[styles.asidebarCollapsed]: asidebarCollapsed(),
		},
	];

	return (
		<aside class={classAside}>
			<AsidebarHeader
				collapsed={asidebarCollapsed}
				setCollapsed={setAsidebarCollapsed}
			/>
			<AsidebarNav />
		</aside>
	);
}

//CUERPO DE TITULO DE ASIDEBAR

type AsidebarHeaderProps = {
	collapsed: boolean;
	setCollapsed: boolean;
};

function AsidebarHeader(props: { event: AsidebarHeaderProps }) {
	return (
		<header class={styles.asidebarHeader}>
			<div class={styles.headerTitle}>
				<PiggyBank />
				<span>Gestión monetaria</span>
			</div>

			<button
				class={styles.setAsidebarCollapsed}
				aria-label={props.event.collapsed() ? "Expandir menú" : "Contraer menú"}
				onClick={() => props.event.setCollapsed((value) => !value)}
			>
				<ChevronRight />
			</button>
		</header>
	);
}

// <------------------------------> \\
// CUERPO DE NAVEGACION DE ASIDEBAR \\
// <------------------------------> \\

function AsidebarNav() {
	return (
		<nav class={styles.asidebarNav}>
			<AsidebarPath />
			<AsidebarAction />
		</nav>
	);
}
