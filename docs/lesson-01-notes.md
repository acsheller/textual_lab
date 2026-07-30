# Lesson 1 Notes

## Project structure

### Why do dependency declarations live in `pyproject.toml` while exact resolved versions live in `uv.lock`?

`pyproject.toml` declares the project's dependency requirements. These requirements
can allow a range of acceptable versions. For example:

```toml
textual>=8.2.8
```

This tells `uv` that the project needs Textual 8.2.8 or a compatible newer
version.

`uv.lock` records the exact versions that `uv` resolved, including indirect
dependencies and package hashes. This makes the environment reproducible: two
people using the same lock file install the same package versions.

The lock file is not a list of dependencies that have passed testing. It is a
precise snapshot produced when `uv` resolves the requirements declared in
`pyproject.toml`.

## The `App` class

### What does `LessonOneApp` inherit from Textual's `App` that an ordinary Python class would not provide?

It inherits Textual's application machinery. This includes management of the
terminal, the application lifecycle, event processing, and the widget tree.

`LessonOneApp` will define what is specific to our program, while `App` supplies
the framework behavior required to run it as a Textual application.

## The `compose()` method

### Why does Textual call `compose()` instead of requiring us to call it ourselves?

Textual owns the application lifecycle. During startup, the framework calls the
app's `compose()` method at the correct time, consumes the widgets it provides,
and mounts them on the app's default screen.

Our app describes its contents through `compose()`. Textual handles when that
description is used and how the resulting widgets are managed.

## `Static` and the widget tree

### After `compose()` yields the `Static` widget, what becomes its parent in the widget tree?

The app's default `Screen` becomes its direct parent. That screen belongs to the
`LessonOneApp` instance. Textual is the framework that calls `compose()` and
mounts the yielded widget, but "Textual" is not itself a node in the widget tree.

Earlier in the lesson, this was simplified to say that the app was the direct
parent. The live tree includes the implicit default screen shown below.

At this point, the tree is:

```text
LessonOneApp
└── Screen
    └── Static ("Hello Textual!")
```

### Are `Header` and `Static` parent and child, or are they siblings?

They are siblings. Both widgets are yielded directly by
`LessonOneApp.compose()`, so Textual mounts both on the app's default screen.
Their order in the composition determines their order among the screen's
children:

```text
LessonOneApp
└── Screen
    ├── Header
    └── Static ("Hello Textual!")
```

## The `Footer` widget

### Does `yield Footer()` draw the footer immediately, or what does it tell Textual to do?

It does not draw the footer immediately. Yielding the `Footer` instance provides
it to Textual as part of the app's composition. Textual then mounts it on the
app's default screen and renders it while managing the application lifecycle.

With the footer included, the widget tree described by `compose()` is:

```text
LessonOneApp
└── Screen
    ├── Header
    ├── Static ("Hello Textual!")
    └── Footer
```

## Progress checkpoint

Completed and reviewed:

- Initial Python 3.13 and `uv` project structure
- The `App` class
- `compose()` and `ComposeResult`
- `Static`
- `Header`
- `Footer`
- Yield order and the current widget tree, including the default screen

The current code passes Ruff's checks and mypy. Ruff's formatter still recommends
formatting `lessons/lesson_01/app.py`.

Next time, continue Lesson 1 with running the application using `uv`. Then examine
what Textual does during startup and connect that lifecycle to the widget tree.
Do not begin Lesson 2.

## Starting the application

### Is `compose()` called when Python defines `LessonOneApp`, when the app is instantiated, or after `run()` starts Textual?

It is called after `run()` starts Textual. Defining `LessonOneApp` creates the
class, and instantiating it creates the app object. Neither step builds the
widget tree by calling `compose()`.

The inherited `run()` method starts Textual's application lifecycle. During that
lifecycle, Textual calls `compose()`, mounts the yielded widgets, and renders the
resulting tree.

Current checkpoint: the executable entry point has been implemented and passes
Ruff and mypy. The next step is to run the application with `uv` and inspect the
result. Lesson 2 has not started.

## Runtime observation

### Why does the application occupy the whole console, and why does the header say `LessonOneApp`?

Textual runs as a full-screen terminal application and gives the app a default
`Screen` that occupies the available terminal area. The `Header`, `Static`, and
`Footer` are mounted as children of that screen.

The header displays the app's title. Because this lesson has not set a custom
title, Textual uses the app class name, `LessonOneApp`, as the default.

## Lesson 1 exercise

### What happens between calling `app.run()` and seeing `Hello Textual!`?

After `app.run()` starts the application lifecycle, Textual calls
`LessonOneApp.compose()`. As the method runs, it creates and yields a `Header`, a
`Static` containing `Hello Textual!`, and a `Footer`, in that order.

Yielding provides those widgets to Textual; it does not render them immediately.
Textual mounts them as siblings on the app's default `Screen`, lays out the
resulting widget tree, and then renders it in the terminal.

## Lesson status

Lesson 1 is complete. Do not begin Lesson 2 until the learner explicitly says
they are ready.
