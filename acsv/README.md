# ACSV - Accounting CSV

A desktop app to view and edit `.acsv` files.

`.acsv` is a file format introduced by `ACSV.app` that extends CSV for accounting purposes.

![Preview](./preview.png)

## Table of Contents

- [Usage Guide](#usage-guide)
    - [Terminology](#terminology)
- [Development Guide](#development-guide)
    - [Installation](#installation)
    - [App Icon](#app-icon)
    - [Building](#building)

## Usage Guide

### Terminology

| Term | Definition |
|------|------------|
| Flow | Money going into an account i.e. income |
| Spend | Money going out of an account i.e. expense |

## Development Guide

Read this section if you want to make changes or contribute to this repository.

This app is built with [Tauri](https://tauri.app/) and [SvelteKit](https://kit.svelte.dev/).

### Installation

This project is written with Tauri. Install [Tauri
prerequisites](https://tauri.app/start/prerequisites).

This project uses [pnpm](https://pnpm.io/installation) as the package manager.

1. Clone this repository.

```sh
git clone git@github.com:j-freddy/acsv.git
cd acsv
```

2. Install dependencies.

```sh
pnpm i
```

3. Build app icon artefacts.

```sh
pnpm tauri icon
```

If everything has been set up correctly, you can now run the command below.
(Note: the first time will take longer to build.)

```sh
# Build the app icon
pnpm tauri icon

# Hot reload: any changes you make to the code will be reflected immediately in 
# the app
pnpm tauri dev
```

Additionally, the following VS Code extensions are recommended.

- [Svelte](https://marketplace.visualstudio.com/items?itemName=svelte.svelte-vscode)
- [Tauri](https://marketplace.visualstudio.com/items?itemName=tauri-apps.tauri-vscode)
- [rust-analyzer](https://marketplace.visualstudio.com/items?itemName=rust-lang.rust-analyzer)

If you move the project to a different location after compiling the Tauri app,
you may encounter this error: `error: failed to run custom build command `.
Clean the Tauri cache with:

```sh
pnpm clean
```

### App Icon

Make sure `app-icon.png` exists, then run the command below, which will generate
the artefacts to `src-tauri/icons/`.

```sh
pnpm tauri icon
```

Details: https://tauri.app/develop/icons/

### Building

Details: https://tauri.app/distribute/

For example, to build a macOS app bundle, run:

```sh
pnpm tauri build --bundles app
```
