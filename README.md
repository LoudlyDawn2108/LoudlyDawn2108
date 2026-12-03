## Hi, I'm LoudlyDawn 👋

Software engineering student at Thuyloi University in Hanoi. I like building backends that have to hold up under load, real-time systems, and tools I end up using every day.

🌐 [Portfolio](https://loudlydawn2108.github.io/my-portfolio-final/) · 📖 [Try bedge in your browser](https://loudlydawn2108.github.io/bedge/)

### What I've built

**[bedge](https://github.com/LoudlyDawn2108/bedge)** · [live](https://loudlydawn2108.github.io/bedge/)
A local-first PDF reader that reads books aloud. MuPDF renders pages and extracts text inside a Web Worker; the text is split into sentences, read with neural TTS, and the current sentence is highlighted and kept on screen. Each book remembers its page, zoom and column layout.
`SolidJS` `TypeScript` `MuPDF` `Web Workers` `IndexedDB`

**[pixelverse](https://github.com/LoudlyDawn2108/pixelverse)**
A real-time shared pixel canvas in the style of r/place. Pixel placements flow through Kafka, canvas state and per-user cooldowns live in Hazelcast, and a Socket.IO gateway pushes every update to connected clients.
`Node.js` `Kafka` `Hazelcast` `Socket.IO` `PostgreSQL` `React`

**[StreamFlix](https://github.com/LoudlyDawn2108/netflix-clone)**
A video streaming platform built as services in different stacks: auth in NestJS, transcoding in .NET, video management in Spring, a Node API gateway and a Next.js frontend, with Docker and Kubernetes manifests. Still in progress.
`NestJS` `.NET` `Spring Boot` `Next.js` `Docker` `Kubernetes`

**[fantasticcode](https://github.com/LoudlyDawn2108/fantasticcode)**
A scriptable CLI harness for coding agents, with pluggable model providers, a workspace-restricted toolset, and sessions you can resume or fork.
`TypeScript` `Node.js` `LLM agents`

**[Ailish](https://github.com/LoudlyDawn2108/Chailish---Mobile-65KTPM)**
An Android app that scores English pronunciation for Vietnamese speakers, either offline (speech recognition plus phoneme alignment against CMUdict) or through Azure Pronunciation Assessment. I led the team and built the architecture and scoring engine.
`Flutter` `Dart` `Azure AI Speech`

**[tcrx](https://github.com/LoudlyDawn2108/tcrx)** + **[tcrx-service](https://github.com/LoudlyDawn2108/tcrx-service)**
A course-registration client for when the university server can't keep up. It queues courses before registration opens, submits them on schedule, and retries failures with exponential backoff. The backend is a Spring Modulith service.
`React` `Spring Boot 3` `Java 21` `PostgreSQL`

<details>
<summary><b>Smaller projects and coursework</b></summary>
<br>

- [cpu-scheduler-viz](https://github.com/LoudlyDawn2108/cpu-scheduler-viz): step-through visualizer for SJF and SRTN CPU scheduling
- [Project-Machine-Learning](https://github.com/LoudlyDawn2108/Project-Machine-Learning): linear regression, regression trees and random forests written from scratch with NumPy
- [FantasticHotel](https://github.com/LoudlyDawn2108/FantasticHotel): SQL Server hotel database with stored procedures, triggers, views and tests
- [epoll-echo-server](https://github.com/LoudlyDawn2108/epoll-echo-server): single-threaded, multi-client echo server in Rust on raw `epoll`
- [pdfest](https://github.com/LoudlyDawn2108/pdfest): the first version of bedge, in Python and Tkinter
- [init.lua](https://github.com/LoudlyDawn2108/init.lua): my Neovim config

</details>

### Tools I use

**Languages:** TypeScript, Java, C#, Python, Dart, C++, Rust, SQL
**Backend & data:** Node.js, NestJS, Spring Boot, ASP.NET Core, Kafka, Hazelcast, PostgreSQL, SQL Server, Redis
**Frontend & mobile:** React, SolidJS, Next.js, Tailwind CSS, Flutter
**Infra & tooling:** Docker, Kubernetes, Linux, Neovim
