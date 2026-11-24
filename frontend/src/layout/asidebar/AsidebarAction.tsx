import { CircleUser, Settings } from "@lucide/solid";
import { createSignal, Show } from "solid-js";

type User = { name: string; email: string };

export default function AsidebarAction() {
	const [user] = createSignal<User | undefined>({
		name: "federico",
		email: "ejemplo@gmail.com",
	});
	return (
		<article>
			<Show when={user()} fallback={<p>iniciar session</p>}>
				<CircleUser />
				<div>
					<span>nombre</span>
					<span>correo</span>
				</div>
			</Show>

			<button>
				<Settings />
			</button>
		</article>
	);
}
