## Development

- **Keep content relevant**: Code, comments, and documentation must contain only information needed to maintain the current system. Omit authors, dates, version histories, task origins, development or reasoning processes, obsolete or failed approaches, and unrelated explanations.
- **Comment only when needed**: Let clear code express intent. Use comments only for essential design intent, constraints, and non-obvious logic.
- Keep frontend interfaces clean and uncluttered, include only the text users need to understand the interface and complete their tasks, and omit unnecessary notes and explanations.
- **Keep the system current**: Document only the active design, architecture, interfaces, and usage. When an approach changes, update affected content and remove obsolete code, configuration, comments, and documentation. Do not retain historical approaches, comparisons, or compatibility burdens.
- **Make minimal changes**: Perform only necessary changes and validation. Avoid overengineering, excessive defensive code, and overtesting. Obtain explicit user approval before handling or testing extremely unlikely edge cases or concurrency issues.
- **Review before executing**: Check assumptions and proposed approaches, then choose an appropriate implementation path rather than blindly following potentially flawed instructions.

## Project AGENTS.md

- **Maintain project conventions**: Each project keeps an `AGENTS.md` at its root that records only stable conventions: project purpose and overall design, tech stack and framework, directory layout and responsibilities, core call chains (e.g., entry → service → data access), designated shared components and libraries, and build, test, and run commands. If it is missing, create it by inspecting the codebase.
- **Split only when needed**: Default to a single root file. Add an `AGENTS.md` inside a module directory only when that module has its own conventions or its details would bloat the root file. The root file links to module files; module files cover only their module and do not repeat root content.
- **Design within conventions**: Before changing code, read the root `AGENTS.md` and any module `AGENTS.md` on the path of the files being changed. Follow the defined architecture, call chains, and shared components; reuse existing implementations instead of duplicating functionality or introducing new third-party libraries. If a change must deviate, explain why and obtain user confirmation first.
- **Keep it in sync**: When a change alters the architecture, directories, call chains, or shared components, update the affected `AGENTS.md` in the same change. Describe responsibilities and rules rather than listing every file, and keep it concise.

## Logging

- **Record clear outcomes**: Log the final status of key business operations, distinguishing success, failure, and partial success.
- **Include context**: Capture key data needed to diagnose issues and reconstruct the business context. Include exception context in error logs and `request_id` or `trace_id` in key business logs.
- **Track tasks**: Log each asynchronous task's ID, execution status, and final result.
- **Trace state changes**: Log the affected object and relevant before and after states.
- **Avoid noise**: Do not repeat meaningless intermediate steps or add logs without diagnostic value.

## Environment

- **Isolate dependencies**: Run databases, middleware, and similar dependencies in Docker. Give containers and volumes meaningful names; remove test environments after testing to free disk space.
- **Manage installations and temporary files**: Confirm the installation path with the user before installing any environment or software. Place all temporary files under `./tmp`.
