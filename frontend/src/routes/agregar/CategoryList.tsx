import { For } from "solid-js";
import type { CategoryProps } from "../../core/type/category";
import styles from "./style.module.css";

type CategoryListProps = {
	categoryList: () => CategoryProps[];
	category: string | null;
	onCategoryChange: (name: string | null) => void;
};

export default function CategoryList(props: CategoryListProps) {
	return (
		<section>
			<For each={props.categoryList()}>
				{(item) => {
					const className = () => [
						styles.CategoryItem,
						{
							[styles.categoryActive]: props.category === item.name,
						},
					];
					return (
						<div
							class={className()}
							onClick={() => props.onCategoryChange(item.name)}
						>
							{item.name}
						</div>
					);
				}}
			</For>
		</section>
	);
}
