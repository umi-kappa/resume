# Resume

[日本語版](./README.md) *(日本語版からCodexで自動翻訳)*

**Masayuki Kurashita**

[GitHub](https://github.com/umi-kappa) · [Zenn](https://zenn.dev/umi_kappa) · [Qiita](https://qiita.com/umi_kappa)

## Professional Summary

After graduating from vocational school, I joined SONICJAM Inc. in April 2011 and learned the fundamentals of interactive design with Flash and ActionScript. At CASE Inc., Bunnyhop Inc. and ICS Inc., I built websites, B2B web applications and game frontends, wrote technical articles and published a book. In October 2017, I joined aptpod, Inc., where I evaluated technologies and designed and built interfaces for in-vehicle devices and remote control systems using React and TypeScript. Since March 2021, I have led the web team of 2–4 at Globee, Inc. for abceed, an AI-powered English learning service. I work across requirements, design, implementation and technology selection. I improve the UI with Vue.js and TypeScript, coordinate specifications with product managers, designers and engineers across disciplines, and use AI to streamline development.

## Experience and Strengths

### Frontend engineering from requirements through automated testing

In 16 years of web development, I have designed and built reliable applications with TypeScript, Vue.js and React. My guiding principle is that people should be able to use an interface without instructions. I selected a video player that protects copyrighted content while letting learners replay phrases instantly, and built an intuitive joystick from scratch. I also introduced visual regression testing with Storybook and Chromatic to improve UI quality and speed up development.

### Leading teams and improving development with AI

As web team lead for an AI-powered English learning service, I manage requirements, hiring and delivery. As development volume grew, I gradually delegated specification writing and reviews so team members could steer their own projects. I introduced shared Claude Code workflows for design, testing, reviews and routine tasks to improve productivity and reduce reliance on individual expertise.

### Working with colleagues and external partners on usability

I worked with designers, product managers and engineers to propose and implement UI changes that reduced navigation and API calls. I built prototypes to help external partners, including film studios, assess how licensing requirements would affect the learning experience. I also documented edge cases such as page reloads and introduced AI reviews to catch gaps early, prevent rework and make the UI intuitive.

## Skill Levels

### Languages

| Technology | Professional experience | Proficiency |
|---|---|---|
| TypeScript | Approx. 9 years | Can tailor code reviews to individual team members. |
| JavaScript | Approx. 14 years | Can tailor code reviews to individual team members. |
| HTML / CSS | Approx. 14 years | Can tailor code reviews to individual team members. |
| ActionScript 3.0 | Approx. 3 years | Can tailor code reviews to individual team members. |

### Frameworks and Libraries

| Technology | Professional experience | Proficiency |
|---|---|---|
| Vue.js | Approx. 5 years | Can tailor code reviews to individual team members. |
| React | Approx. 3 years | Ready to contribute immediately on production projects. |
| Nuxt | Approx. 1 year | Ready to contribute immediately on production projects. |
| Vuex / Pinia | Approx. 5 years | Can tailor code reviews to individual team members. |
| Redux | Approx. 3 years | Ready to contribute immediately on production projects. |
| Vitest | Approx. 2 years | Ready to contribute immediately on production projects. |
| Storybook | Approx. 9 years | Can tailor code reviews to individual team members. |

### Development Tools and Cloud

| Technology | Professional experience | Proficiency |
|---|---|---|
| Claude Code | Approx. 1 year | Set up team workflows for design, implementation, testing and code review, define project rules and automate routine work with Skills. |
| CodeRabbit | Approx. 1 year 6 months | Configure automated AI code reviews and refine review rules to match project coding standards. |
| GitHub Actions | Approx. 4 years | Automate linting, builds and deployments, integrate the GitHub API and maintain project-specific workflows. |
| Chromatic | Approx. 1 year 6 months | Set up visual regression testing with Storybook and automate test runs through GitHub Actions. |
| Vite | Approx. 2 years | Configure development and build environments, customize builds and extend them with custom plugins. |
| webpack | Approx. 9 years | Build and improve environments with loaders and plugins, manage per-environment settings and caching, and migrate across major versions. |
| Vercel | Approx. 1 year | Set up and operate GitHub deployments and manage build settings and environment variables for development, staging and production. |
| Git | Approx. 14 years | Define branching strategies and team conventions to suit development and release workflows. |

## Work Experience

| Dates | Company | Selected work |
|---|---|---|
| Mar 2021 – Present | [Globee, Inc.](#globee-inc) | abceed, web team leadership, corporate website |
| Oct 2017 – Feb 2021 | [aptpod, Inc.](#aptpod-inc) | Construction site detection, vehicle remote control, Terminal Config, driver training |
| Sep 2014 – Sep 2017 | [ICS Inc.](#ics-inc) | 逆転の書, book publication, lottery campaign, ICS MEDIA, パズ億 |
| Sep 2012 – Aug 2014 | [CASE Inc. / Bunnyhop Inc. (now BH Inc.)](#case-inc--bunnyhop-inc-now-bh-inc) | Campaign sites and B2B web applications |
| Oct 2010 – Aug 2012 | [SONICJAM Inc.](#sonicjam-inc) | Interactive Flash content |

[Personal Projects](#personal-projects) · [Technical Writing](#technical-writing) · [Skill Levels](#skill-levels) · [About Me](#about-me)

### Globee, Inc.

#### Web frontend for abceed, an AI-powered English learning service

- **Dates** Mar 2021 – Present
- **Role** Lead Frontend Engineer (team of 2–4)
- **Scope** requirements definition, technology selection, estimation, high-level design, detailed design, implementation, testing, release, operations and maintenance
- **Technologies** TypeScript, Vue.js (v2, v3), Vuex, Pinia, Sass (SCSS), Panda CSS, webpack, Vite, Vitest, Storybook, Chromatic, GitHub Actions, Shaka Player

I lead frontend development for abceed on the web. I design and build learner-facing features and admin screens, select technologies and work with product managers and designers to refine specifications and improve the user experience.

Individuals use the web app to study English, companies use it for employee training, and schools use it for TOEIC and EIKEN preparation. It supports Chromebooks in classrooms and large desktop screens, welcomes users arriving from social media and other services, and offers web-exclusive features.

**Responsibilities**

- **Requirements and specifications** — Led UI and specification decisions for web-specific behavior, including state on reload, navigation guards and focus loss, with product managers and designers.
- **Design and technology selection** — Designed the frontend for learner and admin screens and evaluated libraries against the needs of learners.
- **Implementation and quality** — Led feature development and enhancements in TypeScript and Vue.js. Reviewed design and behavior across the product, including areas outside my own assignments.

##### Fewer screen transitions and API calls in free-form AI conversation practice

A separate scenario details page would have added navigation and required extra logic to restore data on reload. I proposed using the available desktop width to show details in a modal over the list. The designer agreed, and learners can now inspect and change scenarios in fewer steps without leaving the page. Reusing the list data also eliminated a planned API call.

##### Protecting licensed films and TV shows while enabling smooth phrase replay

Film studios required DRM, and learners needed to jump back to a phrase and hear it again immediately. To get early feedback and studio approval, I reused existing HLS assets to prototype the learning controls with hls.js. I chose Video.js for DRM support in production, but repeated quick seeks backward during playback sometimes stopped the video. After testing alternatives, I switched to Shaka Player. This eliminated 100% of those playback failures (0% incidence) while preserving copyright protection and smooth replay.

I documented the process in [How Our Video Library Choices Evolved for Films and TV Shows on abceed Web](https://qiita.com/umi_kappa/items/f91eb2ed1ea3e0594992).

##### One-click social sharing with dynamic Open Graph previews

Learners had to attach a browser-generated image to a social post manually. I proposed sharing a URL instead. Each page generates a dynamic Open Graph preview of the learner’s results and links viewers back to abceed. I researched preview behavior, agreed on data formats with the server team and led implementation of the HTML template and client-side sharing controls. After launch, the share button opened the social posting screen with the URL filled in, reducing 4 steps to 1 click and eliminating manual attachments.

#### Web frontend team leadership and process improvement

- **Dates** Mar 2021 – Present
- **Role** Team Lead (team of 2–4)
- **Scope** requirements definition, specification review, design, implementation
- **Technologies** Claude Code, Storybook, Chromatic, Notion

I have helped run the web frontend team since its early days, leading delivery, recruiting and setting up development and review tools while continuing to write code.

The web team started with 2 people including me, grew to a peak of 4 and currently has 3 members. An additional contractor joined for part of the time when we had 2 team members.

I coordinate delivery with iOS, Android and server engineers, designers, product managers and QA.

**Responsibilities**

- **Delivery and requirements** — Led requirements analysis, specification reviews, UI/UX discussions, URL design and technical research for the web in collaboration with other disciplines.
- **Engineering and team management** — Created issues, assigned tasks, reviewed code and checked features before QA. As I delegated responsibilities, I shifted toward tracking progress, resolving blockers, advising on existing behavior and design, and coordinating with stakeholders.
- **Development tools and processes** — Set up and maintained Storybook and Chromatic for UI verification. Introduced Claude Code for design, implementation and reviews, and shared reusable Skills in the repository for ongoing team improvements.
- **Hiring** — Conducted technical interviews for senior frontend engineers, designed and maintained coding assessments for AI-assisted development and supported onboarding.

##### Delegating delivery while staying hands-on

AI-assisted development increased the number of projects and reviews. To prevent delays, I gradually handed ownership of each project, from specifications through review, to team members. I advise on design and coordinate with stakeholders, giving engineers more autonomy and preserving time for my own development work.

##### Cutting lead time by about 3 days with an AI-assisted checklist

When mobile apps shipped first, unresolved web behavior around reloads, direct links, hover states and responsive layouts delayed implementation. I proposed a web checklist to the CTO, documented it in Notion and introduced AI checks early in planning. More complete specifications and designs reduced rework and cut the time before implementation by about 3 days.

##### Sharing routine workflows through Claude Code Skills

I turned recurring design, implementation and review tasks and team knowledge into Skills that we maintain together in the repository. They support pull request reviews and automate the QA workflow from triage through root cause investigation, issue creation and completion reports. This reduced manual work and reliance on individual team members.

##### Updating hiring assessments for AI-assisted development

I ran technical interviews and coding tests for senior candidates. I redesigned the exercise to allow AI assistance and assess how candidates clarify ambiguous requirements and turn them into specifications alongside their implementation skills.

##### Faster UI checks and pull request reviews with Storybook and Chromatic

I introduced Storybook so reviewers could inspect components without navigating through the app. I then implemented a team member’s proposal to use Chromatic. Visual regression tests now flag unintended changes automatically, and reviewers can inspect deployed previews of each pull request, reducing review effort.

#### Redesign of the [corporate website](https://www.globee.io/)

- **Dates** Apr 2023 – Jun 2023 (3 months)
- **Role** Frontend development and maintenance (team of 2)
- **Scope** estimation, high-level design, detailed design, implementation, testing, release, operations and maintenance
- **Technologies** TypeScript, Vue.js (v3), Vite, vite-ssg, HTML, Sass (SCSS), microCMS

I designed and built the frontend for a complete redesign of the corporate website, including a new investor relations (IR) section ahead of the company’s June 2023 listing.

**Responsibilities**

- Estimated development effort.
- Designed and built the frontend.
- Implemented responsive layouts.
- Designed and implemented UI animations.
- Built news publishing with microCMS.
- Integrated an external IR publishing system.
- Handled the release.
- Updated and maintained the site after launch.

##### Responsive layouts and interaction details

I translated the designer’s layouts into responsive pages for desktop and mobile using CSS container queries. I added hover animations to navigation and buttons and ensured keyboard users could operate the controls.

##### Enabling staff to publish news independently

I introduced microCMS, a headless CMS, so nontechnical staff could add and update news.

I also documented the process so staff could publish without engineering support.

##### Integrating an external IR publishing system

I integrated the vendor’s HTML, CSS and JavaScript into the existing Vue application.

I built reusable components for the shared IR layout and a Vue composable to load external scripts.

### aptpod, Inc.

#### Web app for automated construction site detection at a major city gas utility (proof of concept)

- **Dates** Nov 2020 – Feb 2021 (4 months)
- **Role** Frontend development (team of 4)
- **Scope** estimation, UI/UX design, high-level design, detailed design, implementation, release
- **Technologies** TypeScript, React, Redux, HTML, CSS, Material UI, Maps JavaScript API, webpack

A major city gas supplier used patrol cars to prevent damage to gas pipes from unreported construction, but patrols could cover only a limited area and time window.

I joined a proof of concept (PoC) that used AI to detect construction sites in images from cameras mounted on public buses to make patrols more efficient.

I designed and implemented the web app that let staff review images and locations to identify unreported work.

**Responsibilities**

- **UI/UX design** — Defined screens and workflows from operational requirements, drew wireframes and refined the experience with a designer.
- **System and detailed design** — Selected the frontend architecture and specified screen behavior, state management and integration with the Maps JavaScript API.
- **Implementation and release** — Built the frontend with TypeScript, React, Redux and Material UI and deployed it to the test environment.

##### Reviewing suspected construction sites in sequence

I designed a workflow that let staff assess AI detections online, extending the existing visual patrol process. I placed the photo, map and decision buttons on one screen. After each decision, the app automatically displayed the next candidate so staff could review sites with minimal input.

##### Maintaining UI quality on a short PoC schedule

With no designer assigned to the team, I led the work from screen design through implementation. The team had little experience using UI frameworks, so I selected and introduced one to establish consistent controls. I quickly turned wireframes into an interactive demo for the client, then incorporated feedback from a designer before the deadline.

#### Remote vehicle control web app for a major industrial equipment manufacturer

- **Dates** Jan 2019 – Mar 2019 (3 months)
- **Role** Frontend development (team of 4)
- **Scope** estimation, UI/UX design, high-level design, detailed design, implementation, testing, release
- **Technologies** TypeScript, React, Redux, HTML, CSS, Storybook

I helped build a system that sales representatives could use to demonstrate remote control technology during client meetings.

We developed a smartphone web app that controlled a radio-controlled car remotely so sales staff could easily run demonstrations at customer sites.

The interface had to work without instructions and keep the demonstration running smoothly during a sales meeting.

**Responsibilities**

- **Estimation and scheduling** — Estimated frontend effort and balanced resources and priorities across concurrent projects.
- **UI/UX design** — Mapped the demonstration workflow and refined the controller and error recovery steps with a designer.
- **System and detailed design** — Designed the TypeScript, React and Redux architecture, used Storybook for component design and specified integration with the intdash data transmission platform.
- **Implementation, testing and release** — Implemented the mobile frontend, ran integration tests with the actual car and released the production application.

##### Building a custom joystick

The original Hammer.js joystick had responsiveness and multitouch issues. I replaced it with a custom control that used trigonometry to calculate the angle between the center and the touch point and map it to 8 directions. I tracked only 1 touch to prevent accidental input, sent commands at regular intervals via intdash and stopped transmission when the user lifted their finger.

##### Designing for live sales demonstrations

A designer and I worked through how to operate the controller and recover from mistakes during meetings. After delivery, the client reported that users could operate the system without instructions.

#### Terminal Config, a web app for configuring and monitoring in-vehicle devices

- **Dates** Sep 2018 – around Aug 2020 (approx. 24 months)
- **Role** Frontend development (team of 6)
- **Scope** feasibility testing, estimation, UI/UX design, high-level design, detailed design, implementation, testing, release, operations and maintenance
- **Technologies** TypeScript, React, Redux, HTML, CSS, Storybook, Web Bluetooth API (feasibility testing only), webpack

I helped develop Terminal Config, an in-house product for measurement engineers at automotive manufacturers and other companies, as well as technicians installing devices in vehicles.

Users can check device health, data collection and transmission, and change settings without an internet connection.

I worked from the initial evaluation of communication options through frontend design and implementation to post-release improvements. We delivered in sprints with the product manager, designer and engineers across disciplines.

**Responsibilities**

- **Feasibility and estimation** — Tested offline communication with the Web Bluetooth API and used the results to estimate frontend effort.
- **Technology selection and UI/UX** — Selected frontend technologies and refined field workflows and layouts with the product manager and designer.
- **System and detailed design** — Designed the TypeScript, React and Redux architecture and defined the API with embedded systems engineers.
- **Implementation through maintenance** — Built the frontend, tested integration and behavior on real devices, handed release builds to embedded engineers and delivered improvements in subsequent sprints.

##### Evaluating offline communication options

I built a Web Bluetooth API prototype to retrieve data offline. With few examples available, I studied the specification and implemented Bluetooth Low Energy (BLE) communication. Hardware testing showed that we could not achieve the reliability the product required. Based on these findings, we switched to serving the app from the device itself over a direct Wi-Fi connection, eliminating external dependencies.

##### Making device configuration accessible to field staff

Previously, embedded engineers had to access each device directly to configure it. We gradually expanded the web UI so non-engineers could handle these tasks. I reviewed settings and device behavior with embedded engineers to define the API and worked with the designer on presentation and interactions as I designed and built the frontend.

##### Showing device status at a glance

I worked with a designer to visualize device health, data collection and transmission so field staff could tell whether the device was working. To complement the numbers, I designed and implemented an animation showing data flowing into storage so users could see collection progress at a glance.

#### Web application for driver safety training using vehicle telemetry

- **Dates** Oct 2017 – Feb 2021 (41 months)
- **Role** Frontend development (team of 6)
- **Scope** estimation, high-level design, detailed design, implementation, testing, release, operations and maintenance
- **Technologies** JavaScript, Backbone.js, jQuery, Lodash, HTML, CSS

I helped develop a system for driving schools that train professional drivers, including taxi and truck drivers.

The system analyzes and visualizes in-vehicle data to help trainees recognize driving habits and areas for improvement. The web app registers trainees, issues QR codes, plots routes and vehicle inputs, and displays and prints training results.

I took over the existing web app from the CTO when I joined and served as its sole frontend engineer throughout the project.

**Responsibilities**

- **Estimation** — Estimated all frontend work for new features and enhancements and planned the development schedule.
- **System and detailed design** — Designed features and screens for a new cognitive distraction training module and worked with a designer on interactions, screen layouts and printed reports.
- **Implementation and refactoring** — Extended and maintained the JavaScript codebase using Backbone.js, jQuery and Lodash. Separated responsibilities, consolidated shared logic and improved the development environment.
- **Testing through maintenance** — Ran integration tests across systems with real vehicles at a driving school, released the application and handled ongoing operations and maintenance.

##### Making the existing codebase easier to maintain and extend

Duplicate logic, inconsistent conventions and a disorganized codebase made changes difficult. We lacked the capacity to replace the framework, so I kept Backbone.js and reorganized directories, separated responsibilities, extracted common logic, standardized coding conventions and reviewed the development setup. As I added features, I continued to propose and implement targeted refactoring. Smaller modules limited the impact of changes, and reusable logic and CSS made new features easier to add.

##### Improving screen and print layouts

I reorganized CSS across the app to prevent layouts from breaking when the viewport changed. For printed training results, I corrected misaligned charts, overflowing table text and uneven margins. Better use of the available page area made the reports easier to read.

##### Testing the complete system in the field

I joined engineers from each discipline at a driving school and drove a vehicle myself to test the in-vehicle device, Android app, server and web app together. We isolated problems with sensor readings and connectivity. When the API needed to change on site, I updated the frontend as we tested so we could complete verification.

### ICS Inc.

#### 逆転の書 (Gyakuten no Sho), a mobile game companion app

- **Dates** around Jul 2016 – around May 2017 (approx. 11 months)
- **Role** App development and maintenance (team of 3)
- **Scope** estimation, high-level design, detailed design, implementation, testing, operations and maintenance
- **Technologies** JavaScript, AngularJS, Ionic, Cordova, HTML, CSS

I helped build an unofficial companion app for an Othello-based smartphone game.

The app offered Othello practice, character search and profiles, deck simulations and event notifications.

As a core developer, I built several features for the hybrid iOS and Android app using AngularJS and Ionic.

**Responsibilities**

- Estimated development effort.
- Designed and implemented game companion features.
- Built character search and filters.
- Developed an Othello practice mode.
- Implemented local notifications.
- Tested on physical smartphones.
- Added features and fixed bugs after release.

##### Building the practice mode

I adapted existing Othello game logic to match the target game’s board and built the UI for displaying the board and moving pieces.

##### Searching and browsing character data

The app fetched character data maintained in a spreadsheet and published as JSON on a server. I built search, filters and sorting by character stats, skills and other attributes.

##### Implementing local notifications

I used Cordova to notify players when events started or their stamina recovered.

Because a browser could not reproduce native notifications, I tested the behavior and investigated issues on physical devices.

#### Author of [センサーでなんでもできる おもしろまじめ電子工作](https://www.shuwasystem.co.jp/book/9784798046600.html)

- **Dates** Oct 2016 – Jun 2017 (9 months)
- **Role** Planning, writing and demos (2 people, author and editor, with additional reviews by colleagues)
- **Scope** planning, structure, feasibility testing, demo development, writing, proofreading
- **Technologies** JavaScript, HTML, CSS, Arduino, GitHub

I wrote a beginner’s guide covering electronics fundamentals through internet-connected projects.

Topics included controlling sensors with Arduino, sending and receiving data over the internet and visualizing data with JavaScript.

I used familiar examples such as controlling a home air conditioner from a smartphone while away to show readers the possibilities and enjoyment of combining electronics with web technology.

**Responsibilities**

- Planned the book and outlined its chapters.
- Selected projects and tested their feasibility.
- Built electronics demos and sample programs.
- Took instructional photographs and drew circuit diagrams.
- Wrote the manuscript.
- Reviewed page proofs.
- Revised the manuscript after publication.

##### From technical articles to a book

An editor who read my IoT articles on our technical publication, ICS MEDIA, approached me directly about writing the book.

##### Structuring projects for beginners

With guidance from my editor, I chose the projects and developed the chapter structure.

I started with beginner-friendly sensors and everyday applications that required no complex circuits.

The first half covered simpler projects and the second half introduced more challenging ones. Each chapter contained a complete project, so readers could begin wherever their interests took them.

##### Managing the manuscript on GitHub

I wrote the manuscript in Markdown and tracked it on GitHub. Using version control as I would for software let me review edits and retrieve earlier drafts.

##### Reprints and international editions

By June 2017, the book had reached its 3rd printing, with 3,600 copies in total. Translated editions appeared in Taiwan and China.

<img src="./images/book-ja.jpg" alt="Japanese edition" width="400">

<img src="./images/book-tw.jpg" alt="Taiwanese edition" width="400">

#### Mobile lottery campaign website

- **Dates** Oct 2014 – Dec 2014 (3 months)
- **Role** Frontend development
- **Scope** estimation, high-level design, detailed design, implementation, testing, release
- **Technologies** JavaScript, HTML, CSS

I worked on a smartphone-only campaign site where characters from a TV commercial moved in response to scrolling to introduce the lottery.

I built the interactive frontend, connecting the end of the content to the beginning so visitors could scroll through it repeatedly.

**Responsibilities**

- **Estimation** — Estimated frontend effort and scheduled work based on the creative requirements and animation complexity.
- **System and detailed design** — Designed a custom library for infinite scrolling and parallax and refined the animation and interactions with the director.
- **Implementation** — Built the library and scroll-linked animations in JavaScript, HTML and CSS and tuned rendering performance for smartphones.
- **Testing and release** — Verified rendering performance and behavior on multiple physical smartphones and deployed the site to production.

##### Building a parallax library for infinite scrolling

I could not find a parallax library that supported infinite scrolling at the time, so I built one.

I calculated the scroll position as a proportion of the full content length and used it to control the position and scale of characters and decorative elements through reusable logic.

I added space above and below the content and reset the scroll position at carefully chosen points to create a seamless loop in both directions.

##### Reducing rendering load on smartphones

Moving multiple elements in response to scrolling was expensive on smartphones at the time.

I used CSS transform and translate3d() for GPU acceleration. I scheduled position calculations with requestAnimationFrame() to align them with rendering instead of recalculating on every scroll event. I tested on multiple devices and iterated on performance.

#### Technical writing for ICS MEDIA

- **Dates** Sep 2014 – Sep 2017 (37 months)
- **Role** Article planning, writing and review (team of 8)
- **Scope** planning, technical research and validation, demo development, writing, review, publication
- **Technologies** JavaScript, HTML, CSS, Arduino

I wrote for ICS MEDIA, the company’s technical publication, covering interactive experiences with JavaScript, emerging web technologies and IoT.

I managed articles from concept to publication, drawing on personal interests, lessons from client work and topics the company wanted to share.

**Responsibilities**

- Selected topics and planned articles.
- Researched and tested technologies.
- Built code samples and interactive demos.
- Wrote technical articles.
- Revised articles after internal reviews.
- Reviewed other contributors’ articles.
- Published articles.

##### Demonstrating technologies through hands-on examples

When introducing a web technology, I built demos readers could interact with alongside explanations of how it worked and how to implement it.

I also checked resources such as Can I Use and documented browser support so readers could judge whether a technology was ready for production.

##### Engaging readers with different technical interests

For IoT articles, I chose examples and presentations that helped readers new to electronics and IoT discover what they could build with web technology and enjoy the process.

I wrote both for a broad audience and for readers interested in specific technologies.

#### Ongoing development of the social puzzle game パズ億

- **Dates** Sep 2014 – around Jun 2016 (approx. 22 months)
- **Role** App development and maintenance (team of 4)
- **Scope** high-level design, detailed design, implementation, testing, operations and maintenance
- **Technologies** ActionScript 3.0, Adobe AIR

I joined the development team for a live mobile puzzle game, パズ億.

I added features and maintained the iOS and Android apps built with Adobe AIR. I also created puzzle stages and tuned their difficulty.

**Responsibilities**

- Proposed new puzzle mechanics and defined specifications.
- Added and updated app features.
- Extended the level editor.
- Designed stages and balanced difficulty.
- Tested gameplay on smartphones.
- Diagnosed and fixed bugs.
- Participated in client meetings.

##### Designing and building puzzle mechanics

We brainstormed mechanics as a team. I helped specify triggers and behavior for the selected ideas, then designed and implemented them.

I also extended the level editor so designers could create stages using the new mechanics.

##### Creating stages and balancing difficulty

I built stages with the dedicated editor, imported the exported data into the game and adjusted the difficulty through playtesting.

In the main progression, I designed stages that taught players how each newly unlocked mechanic worked and how to solve puzzles with it through play.

For daily stages, I looked for solutions that required different strategies from previous puzzles to keep players interested.

### CASE Inc. / Bunnyhop Inc. (now BH Inc.)

#### Frontend development for campaign sites and B2B web applications

- **Dates** Sep 2012 – Aug 2014 (24 months)
- **Role** Frontend Engineer
- **Scope** implementation
- **Technologies** JavaScript, Backbone.js, HTML, CSS

I moved from interactive work in Adobe Flash to web frontend development with JavaScript, HTML and CSS. Alongside campaign sites, I built frontends for B2B projects including business applications and surveillance camera systems.

In May 2014, I transferred from CASE Inc. to Bunnyhop Inc. and continued working with the same team.

### SONICJAM Inc.

#### Interactive content production

- **Dates** Oct 2010 – Aug 2012 (23 months)
- **Role** Flash Developer
- **Scope** implementation
- **Technologies** ActionScript 3.0, Adobe Flash, Adobe AIR

I built interactive content in Adobe Flash and ActionScript 3.0, primarily for corporate campaign sites. I turned static designs into animations and interactions and refined motion and controls through feedback from senior colleagues and managers.

I joined as an intern in October 2010 and became a full-time employee after graduation in April 2011.

## Personal Projects

### [PeakRM](https://github.com/umi-kappa/peak-rm), a web app for workout logging and 1RM visualization

- **Dates** Apr 2026 – Present
- **Role** Planning, design and implementation
- **Scope** planning, requirements definition, technology selection, high-level design, detailed design, UX design, UI design, architecture design, implementation, testing, release (currently in development)
- **Technologies** TypeScript, Vue.js (v3), CSS, Vite, IndexedDB (Dexie), PWA, Chart.js, Vitest, Storybook, Chromatic, GitHub Actions

I started PeakRM because I was logging workouts on paper and timing rest intervals in a separate app. It combines workout logs, progress charts based on estimated one-rep max (1RM) and interval timing. I handle planning, requirements, UX, UI design, architecture and implementation. Development is underway ahead of release.

#### Keeping design and UI consistent during AI-assisted development

I maintain a [specification](https://github.com/umi-kappa/peak-rm/blob/main/docs/spec.md), [coding conventions](https://github.com/umi-kappa/peak-rm/blob/main/docs/conventions.md) and [design documentation](https://github.com/umi-kappa/peak-rm/tree/main/docs/design). Keeping UI principles and decision criteria in writing, outside tools such as Figma, helps maintain consistent architecture, implementation and interfaces when working with AI.

#### Designing for use between sets

I based the features and workflows on my own experience logging workouts and timing rest periods at the gym. A single interface lets me record sets, check progress and time intervals during short breaks without having to figure out the next step.

#### Local-first storage and offline access

Connectivity can be unreliable at the gym, so the app works without a persistent backend connection. I used IndexedDB (Dexie) for local-first storage and built a PWA that works offline without login.

## Technical Writing

### Articles

- [Custom Claude Code Skills I Use for Web Frontend Development](https://zenn.dev/umi_kappa/articles/fd63a0792d8fe3)
- [Taking the User Experience Up One Level with Subtle Animation](https://note.com/globee/n/n55c77911a184)
- [Practical Tips for Building a 360° Video Player](https://tech.aptpod.co.jp/entry/2020/03/27/120000)
- [A Frontend Engineer’s Design Checklist](https://tech.aptpod.co.jp/entry/2020/07/31/100000)

### Where I Share My Work

- [GitHub](https://github.com/umi-kappa)
- [Zenn](https://zenn.dev/umi_kappa)
- [Qiita](https://qiita.com/umi_kappa)

## About Me

### What I Value in Development

#### Pursuing UIs That Need No Instructions

Since my days working with Flash, I have cared about interfaces that let people focus on what they want to do. Even a single button should feel inviting and satisfying to press without a flashy animation to draw attention to it. I believe those small moments of ease add up to a UI that needs no instructions.

As I implement a design or specification, I keep asking where users might get lost or struggle. When I spot a problem, I bring a proposed improvement to the product manager and designer. Together we keep refining the UI until people can use it without instructions.

#### Try It First. If It Fails, Try Another Way

When I’m evaluating a new technology or unsure whether an approach is feasible, I build a prototype and test it. Even a failed experiment tells me which path to rule out and frees me to try another. This is how I make decisions about feasibility and technology choices.

I share what I have learned and how I reached my decisions within the team and through technical articles, hoping to help others facing the same uncertainties.

#### Creating an Environment That Makes Development Easier for the Team

I have worked across the development process, from clarifying requirements and creating and assigning tasks to reviews and verification before QA. As AI adoption increases the volume of development, I have been handing over responsibilities to team members, discussing specifications with them, and helping resolve obstacles to progress. Alongside my own development work, I value helping team members make their own decisions and move development forward.

### What I Want to Work on Next

#### Building What Users Truly Need and Continually Improving It

I want to be involved from the stage of deciding what to build and why. By imagining how people will actually use a product, I want to make it easy and pleasant to use. After release, I want to keep improving it based on usage and feedback.

#### Using AI to Make More Time for Product Work

I want to use AI throughout requirements discussions, design, implementation, and reviews so engineers have more time to focus on products and users. Alongside individual use, I want to build ways for the team to use AI effectively.

#### Extending My Frontend Expertise into Other Areas the Product Needs

With frontend development as my core area of expertise, I want to actively contribute to other areas needed to build the product, including backend development and management. While staying hands-on in development, I also want to help solve technical challenges and create an environment that makes development easier for the team.

---

*Last updated: December 12, 2026*
