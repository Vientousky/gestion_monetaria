import { For } from "solid-js";
import styles from "./style.module.css";

type TabProps = {
	name: string;
	handleClick: () => void;
};

type TabComponentProps = {
	tab: TabProps[];
	activeIndex: number;
	setActiveIndex: (index: number) => void;
};

export default function CategoryTabs(props: TabComponentProps) {
	return (
		<section class={styles.tabWrap}>
			<For each={props.tab}>
				{(item, index) => {
					const className = () => [
						styles.tabItem,
						{
							[styles.first]: index() === 0,
							[styles.last]: index() === props.tab.length - 1,
							[styles.active]: index() === props.activeIndex,
						},
					];

					return (
						<button
							type="button"
							class={className()}
							onClick={() => {
								props.setActiveIndex(index());
								item.handleClick();
							}}
						>
							{item.name}
						</button>
					);
				}}
			</For>
		</section>
	);
}
