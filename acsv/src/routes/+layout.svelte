<script lang="ts">
    import ScrollableContainer from "$lib/components/atoms/ScrollableContainer.svelte";
    import Footer from "$lib/components/molecules/Footer.svelte";
    import TitleBar from "$lib/components/molecules/TitleBar.svelte";
    import { footerHeight, titleBarHeight } from "$lib/data/appConfig";
    import { author, description } from "$lib/data/appInfo";
    import { initialiseDocumentState } from "$lib/stores/acsv.svelte";
    import type { Snippet } from "svelte";
    import { onMount } from "svelte";
    import "../app.css";

    interface Props {
        children: Snippet;
    }

    const { children }: Props = $props();

    onMount(() => {
        initialiseDocumentState();
    });
</script>

<svelte:head>
    <meta name="description" content={description} />
    <meta name="author" content={author} />
</svelte:head>

<TitleBar height={titleBarHeight} />
<ScrollableContainer
    height={window.innerHeight - titleBarHeight - footerHeight}
    className="container-fluid"
>
    {@render children()}
</ScrollableContainer>
<Footer height={footerHeight} />

<style>
    @font-face {
        font-family: "General Sans";
        font-style: normal;
        font-weight: 400;
        src: url($lib/fonts/general-sans/regular.otf) format("opentype");
    }

    @font-face {
        font-family: "General Sans";
        font-style: italic;
        font-weight: 700;
        src: url($lib/fonts/general-sans/bold-italic.otf) format("opentype");
    }

    @font-face {
        font-family: "General Sans";
        font-style: normal;
        font-weight: 700;
        src: url($lib/fonts/general-sans/bold.otf) format("opentype");
    }

    @font-face {
        font-family: "General Sans";
        font-style: italic;
        font-weight: 200;
        src: url($lib/fonts/general-sans/extra-light-italic.otf)
            format("opentype");
    }

    @font-face {
        font-family: "General Sans";
        font-style: normal;
        font-weight: 200;
        src: url($lib/fonts/general-sans/extra-light.otf) format("opentype");
    }

    @font-face {
        font-family: "General Sans";
        font-style: italic;
        font-weight: 400;
        src: url($lib/fonts/general-sans/italic.otf) format("opentype");
    }

    @font-face {
        font-family: "General Sans";
        font-style: italic;
        font-weight: 300;
        src: url($lib/fonts/general-sans/light-italic.otf) format("opentype");
    }

    @font-face {
        font-family: "General Sans";
        font-style: normal;
        font-weight: 300;
        src: url($lib/fonts/general-sans/light.otf) format("opentype");
    }

    @font-face {
        font-family: "General Sans";
        font-style: normal;
        font-weight: 500;
        src: url($lib/fonts/general-sans/medium.otf) format("opentype");
    }

    @font-face {
        font-family: "General Sans";
        font-style: italic;
        font-weight: 500;
        src: url($lib/fonts/general-sans/medium-italic.otf) format("opentype");
    }

    @font-face {
        font-family: "General Sans";
        font-style: italic;
        font-weight: 600;
        src: url($lib/fonts/general-sans/semibold-italic.otf) format("opentype");
    }

    @font-face {
        font-family: "General Sans";
        font-style: normal;
        font-weight: 600;
        src: url($lib/fonts/general-sans/semibold.otf) format("opentype");
    }
</style>
