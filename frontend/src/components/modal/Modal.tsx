import type { JSX } from "@solidjs/web/jsx-runtime";
import { createEffect } from "solid-js";
import styles from "./styles.module.css";

type ModalProps = {
	open: () => boolean;
	onClose: () => boolean;
	children: JSX.Element;
};

export default function Modal(props: ModalProps) {
	let dialog!: HTMLDialogElement;

	createEffect(
		() => props.open(),
		(open) => {
			if (open) dialog.showModal();
			else dialog.close();
		},
	);

	return (
		<dialog
			ref={dialog}
			class={styles.modalStructure}
			onClose={props.onClose}
			onClick={(e) => {
				if (e.target === dialog) props.onClose();
			}}
		>
			{" "}
			{props.children}{" "}
		</dialog>
	);
}
