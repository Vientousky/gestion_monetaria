import { Show } from "solid-js";
import styles from "./styles.module.css";

type PaginationNumberProps = {
	page: number | string;
	path: string;
	position?: "first" | "last" | "middle" | "single";
	isActive: boolean;
};

export default function PaginationNumber(props: PaginationNumberProps) {
	const className = [
		styles.paginationNumberBotton,
		{
			[styles.roundedStart]:props.position === "first" || props.position === "single",
			[styles.roundedEnd]: props.position === "last" || props.position === "single",
			[styles.currentPage]: props.isActive,
			[styles.clickablePage]: !props.isActive && props.position !== "middle",
			[styles.ellipsisPage]: props.position === "middle",
		},
	];

	return (
		<Show
			when={props.isActive || props.position === "middle"}
			fallback={<div class={className}>{props.page}</div>}
		>
			<a class={className} href={props.path}>
				{props.page}
			</a>
		</Show>
	);
}
