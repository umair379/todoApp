---
id: 004
title: Generate implementation tasks
stage: tasks
date: 2026-01-02
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-console-todo-app
branch: 001-console-todo-app
user: user
command: /sp.tasks
labels: ["tasks", "tdd", "user-stories", "implementation"]
links:
  spec: specs/001-console-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-console-todo-app/tasks.md
tests:
  - N/A (task planning phase - no code yet)
---

## Prompt

/sp.tasks

## Response snapshot

Successfully generated comprehensive implementation tasks for Phase I In-Memory Python Console Todo App, organized by user story with strict TDD workflow.

**Branch**: `001-console-todo-app`
**Tasks Location**: `specs/001-console-todo-app/tasks.md`

### Task Organization Summary

**Total Tasks**: 80
- **Phase 1 (Setup)**: 6 tasks - Project structure and configuration
- **Phase 2 (Foundational)**: 13 tasks - Core infrastructure (BLOCKS all user stories)
- **Phase 3 (US1: Add/View)**: 13 tasks - MVP capability
- **Phase 4 (US5: Navigation)**: 7 tasks - UX/Help system
- **Phase 5 (US2: Complete)**: 9 tasks - Task tracking
- **Phase 6 (US3: Update)**: 7 tasks - Edit capability
- **Phase 7 (US4: Delete)**: 7 tasks - Cleanup capability
- **Phase 8 (Polish)**: 18 tasks - Edge cases, docs, validation

### User Story Mapping

**US1 - Add and View (P1)**: T020-T032 (13 tasks)
- Foundation for all other stories
- Tests: 4 test tasks (unit + integration)
- Implementation: Service (add_todo, list_todos), CLI (handle_add, handle_list, display), menu loop, entry point

**US5 - Navigation (P1)**: T033-T039 (7 tasks)
- Critical UX improvement
- Tests: 4 test tasks (help, invalid commands, quit)
- Implementation: handle_help, handle_quit, welcome message, error handling

**US2 - Mark Complete (P2)**: T040-T048 (9 tasks)
- Tests: 4 test tasks (mark complete, idempotent, get_todo)
- Implementation: Service (get_todo, mark_complete), CLI (handle_complete), status display

**US3 - Update Title (P3)**: T049-T055 (7 tasks)
- Tests: 3 test tasks (update valid, validation errors)
- Implementation: Service (update_todo_title), CLI (handle_update)

**US4 - Delete (P4)**: T056-T062 (7 tasks)
- Tests: 3 test tasks (delete, edge cases)
- Implementation: Service (delete_todo), CLI (handle_delete)

### TDD Workflow Implementation

**Constitution Compliance**: Strict TDD enforced
- Tests written FIRST (Red phase)
- Verify tests FAIL before implementation
- Implement minimal code (Green phase)
- Refactor while keeping tests passing

**Test Task Distribution**:
- **Foundational**: 3 test tasks (validators, model, storage)
- **US1**: 4 test tasks (add_todo, list_todos, add command, list command)
- **US5**: 4 test tasks (help, quit, invalid command, integration)
- **US2**: 4 test tasks (get_todo, mark_complete, integration)
- **US3**: 3 test tasks (update_todo_title, integration)
- **US4**: 3 test tasks (delete_todo, integration)
- **Polish**: 5 test tasks (edge cases, performance)
- **Total**: 26 test tasks ensuring >90% coverage

### Task Format Validation

**All 80 tasks follow strict format**: ✅ PASSED

Format: `- [ ] [ID] [P?] [Story?] Description with file path`

**Format Compliance**:
- ✅ All tasks start with `- [ ]` checkbox
- ✅ All tasks have sequential ID (T001-T080)
- ✅ [P] marker on 41 parallelizable tasks
- ✅ [Story] label on all user story tasks (US1-US5)
- ✅ All tasks include specific file paths
- ✅ Clear action verbs (Create, Implement, Write, Run, etc.)

**Example Valid Tasks**:
- `- [ ] T001 Create project directory structure: todo_app/ with subdirs...`
- `- [ ] T020 [P] [US1] Write unit tests for TodoService.add_todo() in tests/unit/test_todo_service.py`
- `- [ ] T025 [US1] Implement todo_app/services/todo_service.py with add_todo() and list_todos() methods`

### Dependency Graph

**Phase Dependencies**:
```
Setup (Phase 1)
    ↓
Foundational (Phase 2) ← BLOCKER
    ↓
    ├→ US1: Add/View (P1) → MVP
    ├→ US5: Navigation (P1) → Enhanced UX
    ├→ US2: Complete (P2) → Task tracking
    ├→ US3: Update (P3) → Edit capability
    ├→ US4: Delete (P4) → Cleanup
    ↓
Polish (Phase 8) → Production Ready
```

**User Story Independence**:
- ✅ US1: No dependencies (after Foundational)
- ✅ US5: No dependencies (builds on US1 menu but independent)
- ✅ US2: No dependencies (after Foundational)
- ✅ US3: No dependencies (after Foundational)
- ✅ US4: No dependencies (after Foundational)

**Key Insight**: All user stories can be developed in parallel after Foundational phase completes.

### Parallel Execution Opportunities

**41 tasks marked [P]** can run in parallel:

**Setup Phase** (5 parallel tasks after T001):
- T002, T003, T004, T005, T006

**Foundational Phase** (6 parallel opportunities):
- Test writing: T009, T011, T014 (different files)
- Implementation: T008, T012, T015 (after tests)

**User Story Phases** (30+ parallel opportunities):
- Within each story: All test tasks can run in parallel
- Across stories: All stories can be developed in parallel (by different developers)

**Example - US1 Test Phase**:
```bash
# All 4 can run simultaneously:
T020: tests/unit/test_todo_service.py (add_todo tests)
T021: tests/unit/test_todo_service.py (list_todos tests)
T022: tests/integration/test_cli_integration.py (add command)
T023: tests/integration/test_cli_integration.py (list command)
```

### MVP Scope

**Phases 1-3 (32 tasks)** = Minimal Viable Product:
- Setup (6 tasks)
- Foundational (13 tasks)
- US1: Add/View (13 tasks)

**Result**: Functional todo app that can add and list todos
- Can demo immediately
- Delivers core value
- Independently testable

**Incremental Delivery Path**:
1. MVP (Phases 1-3) → Demo and deploy
2. + US5 (Phase 4) → Better UX
3. + US2 (Phase 5) → Task tracking
4. + US3 (Phase 6) → Edit capability
5. + US4 (Phase 7) → Full CRUD
6. + Polish (Phase 8) → Production ready

### Implementation Strategy

**Single Developer** (Sequential):
1. Phase 1 (Setup) → 6 tasks
2. Phase 2 (Foundational) → 13 tasks (MUST complete before stories)
3. Phase 3 (US1) → 13 tasks → CHECKPOINT (MVP)
4. Phase 4 (US5) → 7 tasks → CHECKPOINT
5. Phase 5 (US2) → 9 tasks → CHECKPOINT
6. Phase 6 (US3) → 7 tasks → CHECKPOINT
7. Phase 7 (US4) → 7 tasks → CHECKPOINT
8. Phase 8 (Polish) → 18 tasks → DONE

**3 Developers** (Parallel):
1. Together: Phase 1 + Phase 2 (19 tasks)
2. Dev A: Phase 3 (US1) | Dev B: Phase 4 (US5) | Dev C: Phase 5 (US2)
3. Any Dev: Phase 6 (US3) then Phase 7 (US4)
4. Together: Phase 8 (Polish)

**Result**: 3x faster after Foundational phase completes.

### Constitution Compliance

**All Requirements Met**: ✅

- ✅ TDD workflow enforced (tests FIRST, then implementation)
- ✅ >90% coverage target (26 test tasks + edge cases)
- ✅ User stories independently testable
- ✅ Clear checkpoints after each story
- ✅ All tasks include specific file paths
- ✅ No external runtime dependencies
- ✅ Python 3.13+ specified
- ✅ Stdlib only (pytest/ruff are dev deps)

### File Path Specificity

**All 80 tasks include exact file paths**:
- `todo_app/models/todo.py`
- `todo_app/services/todo_service.py`
- `todo_app/storage/in_memory_store.py`
- `todo_app/cli/commands.py`
- `todo_app/cli/menu.py`
- `todo_app/cli/display.py`
- `todo_app/validators/todo_validator.py`
- `tests/unit/test_*.py`
- `tests/integration/test_cli_integration.py`
- `tests/fixtures/sample_todos.py`

**No Ambiguity**: Every task is immediately executable.

## Outcome

- ✅ Impact: Complete task breakdown (80 tasks) organized by user story for independent development and testing
- 🧪 Tests: 26 test tasks defined following strict TDD workflow (write FIRST, fail, then implement)
- 📁 Files: Created 1 file (tasks.md with comprehensive task list)
- 🔁 Next prompts: `/sp.implement` to execute tasks with TDD cycle
- 🧠 Reflection: Task organization by user story enables parallel development and incremental delivery. Each story is independently testable with clear checkpoints. TDD workflow enforced at every step. MVP scope clearly identified (32 tasks). All 80 tasks follow strict checklist format with file paths. 41 parallelizable tasks identified. Foundation phase (13 tasks) blocks all stories but enables parallel story development afterward.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Format validation PASS (all 80 tasks follow checklist format)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to `/sp.implement` to validate that tasks are specific enough for autonomous LLM execution
