import { ChevronDown, ChevronLeft } from "@lucide/solid";
import { Show } from "solid-js";
import styles from "./styles.module.css";

type PaginationArrowProps = {
	path: string;
	direction: "left" | "right";
	isDisabled?: boolean;
};

export default function PaginationArrow(props: PaginationArrowProps) {

	const icon = props.direction === "left" ? <ChevronLeft /> : <ChevronDown />;
	const className = [
		styles.paginationArrowButton,
		{
			[styles.disabledArrow]: props.isDisabled,
			[styles.activeArrow]: !props.isDisabled,
			[styles.arrowLeft]: props.direction === "left",
			[styles.arrowRight]: props.direction === "right",
		},
	];

	return (
		<Show
			when={!props.isDisabled}
			fallback={<div class={className}> {icon} </div>}
		>
			<a class={className} href={props.path}>
				{icon}
			</a>
		</Show>
	);
}
