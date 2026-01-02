# Tasks: In-Memory Python Console Todo App

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: This project follows strict TDD per constitution - tests are written FIRST, must FAIL, then implementation follows.

**Organization**: Tasks are grouped by user story (P1-P4 priorities) to enable independent implementation and testing of each story.

## Format: `- [ ] [ID] [P?] [Story?] Description`

- **Checkbox**: `- [ ]` (required for all tasks)
- **[ID]**: Sequential task number (T001, T002, etc.)
- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: User story this task belongs to (US1-US5 map to User Stories 1-5)
- **File paths**: Included in every description

## Path Conventions

Based on plan.md - Single project structure:
- **Application code**: `todo_app/` (models, services, storage, cli, validators)
- **Tests**: `tests/` (unit, integration, fixtures)
- **Config**: Repository root (pyproject.toml, pytest.ini, etc.)

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Create project structure and configure development environment

- [ ] T001 Create project directory structure: todo_app/ with subdirs (models/, services/, storage/, cli/, validators/), tests/ with subdirs (unit/, integration/, fixtures/), and __init__.py files
- [ ] T002 Create pyproject.toml with project metadata, Python 3.13+ requirement, and dev dependencies (pytest, pytest-cov, ruff, mypy)
- [ ] T003 [P] Create pytest.ini with test discovery config and coverage settings
- [ ] T004 [P] Create .python-version file with content "3.13"
- [ ] T005 [P] Create README.md with project overview and basic usage instructions
- [ ] T006 [P] Create .gitignore for Python projects (__pycache__/, venv/, .pytest_cache/, htmlcov/, *.pyc)

**Checkpoint**: Project structure ready, dependencies defined

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Custom Exceptions (Used Across All Stories)

- [ ] T007 Create todo_app/exceptions.py with ValidationError, TodoNotFoundError, and CommandError classes

### Validation Module (Used by US1, US2, US3)

- [ ] T008 Create todo_app/validators/__init__.py (empty package marker)
- [ ] T009 [P] Write unit tests for title validation in tests/unit/test_validators.py (empty title, whitespace-only, max 500 chars, unicode support)
- [ ] T010 Implement todo_app/validators/todo_validator.py with validate_title() and validate_id() functions

### Domain Model (Used by US1, US2, US3, US4)

- [ ] T011 [P] Write unit tests for Todo model in tests/unit/test_todo_model.py (creation, validation, immutability, string representations)
- [ ] T012 Implement todo_app/models/__init__.py (empty package marker)
- [ ] T013 Implement todo_app/models/todo.py with Todo dataclass (id, title, completed, created_at) and __post_init__ validation

### Storage Layer (Used by US1, US2, US3, US4)

- [ ] T014 [P] Write unit tests for InMemoryStore in tests/unit/test_storage.py (save, find_by_id, find_all, delete, get_next_id, list/dict sync)
- [ ] T015 Implement todo_app/storage/__init__.py (empty package marker)
- [ ] T016 Implement todo_app/storage/in_memory_store.py with hybrid list+dict storage, ID counter, and all CRUD operations

### Test Fixtures (Used Across All Story Tests)

- [ ] T017 Create tests/__init__.py (empty package marker)
- [ ] T018 Create tests/fixtures/__init__.py (empty package marker)
- [ ] T019 [P] Create tests/fixtures/sample_todos.py with pytest fixtures for common test data (empty store, store with sample todos, edge case titles)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Todos (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todos and view the complete list, providing the foundational CRUD capability

**Independent Test**: Launch the application, add one or more todos, list them, and verify the todos appear correctly with ID, title, and status

### Tests for User Story 1 (TDD: Write FIRST, Ensure FAIL)

> **CRITICAL**: Write these tests FIRST, run them, verify they FAIL, then implement

- [ ] T020 [P] [US1] Write unit tests for TodoService.add_todo() in tests/unit/test_todo_service.py (valid title, empty title error, long title error, verify ID assignment, verify created_at)
- [ ] T021 [P] [US1] Write unit tests for TodoService.list_todos() in tests/unit/test_todo_service.py (empty list, single todo, multiple todos, chronological ordering)
- [ ] T022 [P] [US1] Write integration test for add command in tests/integration/test_cli_integration.py (add todo, verify confirmation, list and verify appears)
- [ ] T023 [P] [US1] Write integration test for list command in tests/integration/test_cli_integration.py (empty state message, list multiple todos with formatting)

### Implementation for User Story 1

- [ ] T024 [US1] Implement todo_app/services/__init__.py (empty package marker)
- [ ] T025 [US1] Implement todo_app/services/todo_service.py with add_todo() and list_todos() methods (depends on T010, T013, T016)
- [ ] T026 [US1] Create todo_app/cli/__init__.py (empty package marker)
- [ ] T027 [P] [US1] Implement todo_app/cli/display.py with display_todo_list() function for formatted console output (table format, status indicators)
- [ ] T028 [P] [US1] Write unit tests for handle_add command in tests/unit/test_commands.py (valid input, empty input, long title, verify output format)
- [ ] T029 [P] [US1] Write unit tests for handle_list command in tests/unit/test_commands.py (empty list message, formatted output with multiple todos)
- [ ] T030 [US1] Implement todo_app/cli/commands.py with handle_add() and handle_list() functions (depends on T025, T027)
- [ ] T031 [US1] Implement todo_app/cli/menu.py with main loop, command parsing, and dispatcher calling handle_add and handle_list (depends on T030)
- [ ] T032 [US1] Create todo_app/__main__.py as entry point calling menu.main() (depends on T031)

**Checkpoint**: Run `python -m todo_app` - should be able to add and list todos. User Story 1 fully functional and independently testable.

---

## Phase 4: User Story 5 - Navigate the Application (Priority: P1)

**Goal**: Provide clear menu, help information, and graceful error handling so users can discover commands without external documentation

**Independent Test**: Launch the application, verify welcome message and menu appear, request help, enter invalid command and verify helpful error

**Note**: Implementing this P1 story now improves UX for testing subsequent stories

### Tests for User Story 5 (TDD: Write FIRST, Ensure FAIL)

- [ ] T033 [P] [US5] Write unit tests for handle_help in tests/unit/test_commands.py (verify help text includes all commands with examples)
- [ ] T034 [P] [US5] Write integration test for help command in tests/integration/test_cli_integration.py (help displays all available commands)
- [ ] T035 [P] [US5] Write integration test for invalid command handling in tests/integration/test_cli_integration.py (unknown command shows error with suggestion)
- [ ] T036 [P] [US5] Write integration test for quit command in tests/integration/test_cli_integration.py (quit exits gracefully with goodbye message)

### Implementation for User Story 5

- [ ] T037 [US5] Implement handle_help() and handle_quit() in todo_app/cli/commands.py (add to existing file from US1)
- [ ] T038 [US5] Add welcome message, menu display, and invalid command handling to todo_app/cli/menu.py (enhance existing file from US1)
- [ ] T039 [US5] Add command dispatcher with "help" and "quit" to todo_app/cli/menu.py

**Checkpoint**: Application now has full navigation UX. User Stories 1 and 5 both work independently.

---

## Phase 5: User Story 2 - Mark Todos as Complete (Priority: P2)

**Goal**: Enable users to mark todos as complete to track progress and distinguish finished from pending work

**Independent Test**: Add several todos, mark specific ones as complete, list todos, and verify completed todos are visually distinguished

### Tests for User Story 2 (TDD: Write FIRST, Ensure FAIL)

- [ ] T040 [P] [US2] Write unit tests for TodoService.get_todo() in tests/unit/test_todo_service.py (existing ID returns todo, non-existent ID raises TodoNotFoundError, invalid ID raises ValidationError)
- [ ] T041 [P] [US2] Write unit tests for TodoService.mark_complete() in tests/unit/test_todo_service.py (incomplete→complete, idempotent behavior, non-existent ID error)
- [ ] T042 [P] [US2] Write integration test for complete command in tests/integration/test_cli_integration.py (add todo, mark complete, list and verify status changed)
- [ ] T043 [P] [US2] Write integration test for idempotent complete in tests/integration/test_cli_integration.py (mark same todo complete twice, no error)

### Implementation for User Story 2

- [ ] T044 [US2] Implement get_todo() and mark_complete() in todo_app/services/todo_service.py (add to existing file from US1)
- [ ] T045 [P] [US2] Write unit tests for handle_complete in tests/unit/test_commands.py (valid ID, invalid ID, missing ID, output format)
- [ ] T046 [US2] Implement handle_complete() in todo_app/cli/commands.py (add to existing file, depends on T044)
- [ ] T047 [US2] Add "complete" command to dispatcher in todo_app/cli/menu.py
- [ ] T048 [US2] Update display_todo_list() in todo_app/cli/display.py to show completion status indicators ([✓] Done vs [ ] Pending)

**Checkpoint**: Can now mark todos as complete. User Stories 1, 2, and 5 all work independently.

---

## Phase 6: User Story 3 - Update Todo Details (Priority: P3)

**Goal**: Enable users to update todo titles to correct mistakes or refine task descriptions

**Independent Test**: Add a todo, update its title, list todos, and verify the change persists

### Tests for User Story 3 (TDD: Write FIRST, Ensure FAIL)

- [ ] T049 [P] [US3] Write unit tests for TodoService.update_todo_title() in tests/unit/test_todo_service.py (valid update, empty title error, long title error, non-existent ID error, verify other fields unchanged)
- [ ] T050 [P] [US3] Write integration test for update command in tests/integration/test_cli_integration.py (add todo, update title, list and verify changed)
- [ ] T051 [P] [US3] Write integration test for update validation in tests/integration/test_cli_integration.py (update with empty title shows error)

### Implementation for User Story 3

- [ ] T052 [US3] Implement update_todo_title() in todo_app/services/todo_service.py (add to existing file, depends on T044 for get_todo)
- [ ] T053 [P] [US3] Write unit tests for handle_update in tests/unit/test_commands.py (valid input, missing args, invalid ID, output format)
- [ ] T054 [US3] Implement handle_update() in todo_app/cli/commands.py (add to existing file, depends on T052)
- [ ] T055 [US3] Add "update" command to dispatcher in todo_app/cli/menu.py

**Checkpoint**: Can now update todo titles. User Stories 1, 2, 3, and 5 all work independently.

---

## Phase 7: User Story 4 - Delete Todos (Priority: P4)

**Goal**: Enable users to delete todos that are no longer relevant to keep the list focused

**Independent Test**: Add several todos, delete specific ones, list remaining todos, and verify deleted items no longer appear

### Tests for User Story 4 (TDD: Write FIRST, Ensure FAIL)

- [ ] T056 [P] [US4] Write unit tests for TodoService.delete_todo() in tests/unit/test_todo_service.py (successful deletion, non-existent ID error, verify subsequent get_todo fails)
- [ ] T057 [P] [US4] Write integration test for delete command in tests/integration/test_cli_integration.py (add todos, delete one, list and verify removed)
- [ ] T058 [P] [US4] Write integration test for delete edge cases in tests/integration/test_cli_integration.py (delete last todo shows empty message, delete non-existent ID shows error)

### Implementation for User Story 4

- [ ] T059 [US4] Implement delete_todo() in todo_app/services/todo_service.py (add to existing file, depends on T044 for get_todo)
- [ ] T060 [P] [US4] Write unit tests for handle_delete in tests/unit/test_commands.py (valid ID, invalid ID, missing ID, output format)
- [ ] T061 [US4] Implement handle_delete() in todo_app/cli/commands.py (add to existing file, depends on T059)
- [ ] T062 [US4] Add "delete" command to dispatcher in todo_app/cli/menu.py

**Checkpoint**: All user stories (1-5) now complete and independently functional.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements affecting multiple user stories, edge cases, and documentation

### Edge Case Testing

- [ ] T063 [P] Write parametrized tests for extremely long titles (10,000 chars) in tests/unit/test_validators.py
- [ ] T064 [P] Write parametrized tests for special characters in titles (emoji, quotes, newlines) in tests/unit/test_validators.py
- [ ] T065 [P] Write parametrized tests for invalid IDs (negative, zero, non-numeric) in tests/unit/test_validators.py
- [ ] T066 [P] Write performance test for 100+ todos in tests/unit/test_storage.py (verify <1s list time)
- [ ] T067 [P] Write integration test for Ctrl+C handling in tests/integration/test_cli_integration.py (graceful exit)

### Error Message Improvements

- [ ] T068 Enhance error messages in todo_app/cli/commands.py to follow structured format (✗ Error: ... / Suggestion: ...)
- [ ] T069 Add "did you mean?" suggestion for similar commands in todo_app/cli/menu.py (e.g., "delet" → suggest "delete")

### Documentation

- [ ] T070 [P] Update README.md with full usage examples, installation instructions, and development workflow
- [ ] T071 [P] Add docstrings to all public functions/classes using Google style (models, services, storage, cli, validators)
- [ ] T072 [P] Verify quickstart.md instructions work end-to-end (setup, run tests, run app)

### Code Quality

- [ ] T073 Run ruff format on entire codebase and fix any issues
- [ ] T074 Run ruff check --fix on entire codebase and address remaining linting issues
- [ ] T075 Run pytest --cov=todo_app --cov-report=term-missing and verify >90% coverage
- [ ] T076 [P] Add type hints to critical functions and run mypy (optional for Phase I but recommended)

### Final Validation

- [ ] T077 Run all unit tests and verify 100% pass
- [ ] T078 Run all integration tests and verify 100% pass
- [ ] T079 Manual testing: Execute each user story acceptance scenario from spec.md and verify all pass
- [ ] T080 Verify constitution compliance: No external runtime deps, >90% coverage, PEP 8 compliant, all requirements met

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup (Phase 1) - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational (Phase 2) completion
  - US1 + US5 (P1 stories) can proceed in parallel after Phase 2
  - US2, US3, US4 can proceed in parallel after Phase 2 (though US2 may want US1 for manual testing)
  - Or sequential: US1 → US5 → US2 → US3 → US4 (priority order)
- **Polish (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

**NO BLOCKING DEPENDENCIES** between stories - each is independently implementable and testable:

- **US1 (Add and View)**: Depends only on Foundational phase
- **US5 (Navigate)**: Depends only on Foundational phase (but builds on US1's menu.py)
- **US2 (Mark Complete)**: Depends only on Foundational phase (references get_todo which is added in US2)
- **US3 (Update Title)**: Depends only on Foundational phase (references get_todo from US2)
- **US4 (Delete)**: Depends only on Foundational phase (references get_todo from US2)

**Recommended Order** (for single developer):
1. Phase 1 (Setup) → Phase 2 (Foundational) → checkpoint
2. Phase 3 (US1: Add/View) → checkpoint, test independently
3. Phase 4 (US5: Navigation) → checkpoint, test independently
4. Phase 5 (US2: Complete) → checkpoint, test independently
5. Phase 6 (US3: Update) → checkpoint, test independently
6. Phase 7 (US4: Delete) → checkpoint, test independently
7. Phase 8 (Polish) → final validation

### Within Each Phase

**Foundational Phase (Must Complete in Order)**:
1. Exceptions (T007)
2. Validators: Tests (T009) → Implementation (T010)
3. Model: Tests (T011) → Implementation (T012-T013)
4. Storage: Tests (T014) → Implementation (T015-T016)
5. Fixtures (T017-T019)

**Each User Story Phase (TDD Order)**:
1. Tests FIRST (all test tasks marked [P] can run in parallel)
2. Verify tests FAIL
3. Implementation (service → CLI)
4. Verify tests PASS
5. Manual testing per acceptance scenarios

### Parallel Opportunities

#### Setup Phase (6 tasks - all can run in parallel after T001):
- T002, T003, T004, T005, T006 (all [P])

#### Foundational Phase:
- Within test writing: T009, T011, T014 can run in parallel
- Within implementation: T008, T012, T015 can run in parallel (after respective tests)

#### User Story 1:
- All tests: T020, T021, T022, T023 (all [P])
- After service done: T027, T028, T029 (all [P])

#### User Story 5:
- All tests: T033, T034, T035, T036 (all [P])

#### User Story 2:
- All tests: T040, T041, T042, T043 (all [P])
- T045, T048 (both [P] after T044 done)

#### User Story 3:
- All tests: T049, T050, T051 (all [P])
- T053 [P] (after T052 done)

#### User Story 4:
- All tests: T056, T057, T058 (all [P])
- T060 [P] (after T059 done)

#### Polish Phase:
- Most tasks marked [P] can run in parallel: T063-T067, T070-T072, T076

---

## Parallel Execution Examples

### Phase 2 (Foundational) - Test Writing

```bash
# All three test files can be written in parallel:
Task T009: "Write unit tests for title validation in tests/unit/test_validators.py"
Task T011: "Write unit tests for Todo model in tests/unit/test_todo_model.py"
Task T014: "Write unit tests for InMemoryStore in tests/unit/test_storage.py"
```

### Phase 3 (User Story 1) - Test Writing

```bash
# All four test tasks can run in parallel:
Task T020: "Write unit tests for TodoService.add_todo() in tests/unit/test_todo_service.py"
Task T021: "Write unit tests for TodoService.list_todos() in tests/unit/test_todo_service.py"
Task T022: "Write integration test for add command in tests/integration/test_cli_integration.py"
Task T023: "Write integration test for list command in tests/integration/test_cli_integration.py"
```

### Multiple User Stories in Parallel (Team Strategy)

```bash
# After Foundational phase completes, assign developers to different stories:
Developer A: Phase 3 (US1: Add and View) - T020 through T032
Developer B: Phase 4 (US5: Navigation) - T033 through T039
Developer C: Phase 5 (US2: Mark Complete) - T040 through T048

# Each developer works their story independently and tests independently
```

---

## Implementation Strategy

### MVP First (Minimum Viable Product)

**Phases 1 + 2 + 3 only** = Functional todo app with add and list operations

1. Complete Phase 1: Setup (T001-T006)
2. Complete Phase 2: Foundational (T007-T019) - **CRITICAL BLOCKER**
3. Complete Phase 3: User Story 1 (T020-T032)
4. **STOP and VALIDATE**:
   - Run `python -m todo_app`
   - Add 3 todos
   - List todos
   - Verify all 3 appear in order
   - **MVP READY** - can demo and deploy!

### Incremental Delivery

1. **Foundation** (Phases 1-2): Setup + Core infrastructure → Can write tests
2. **MVP** (Phase 3): Add/View todos → Usable app, can demo
3. **Enhanced UX** (Phase 4): Navigation/Help → Discoverable commands
4. **Feature Complete** (Phases 5-7): Complete, Update, Delete → Full CRUD
5. **Production Ready** (Phase 8): Polish, edge cases, documentation → Ship it!

Each increment adds value and can be deployed independently.

### Parallel Team Strategy

With 3 developers:

1. **Together**: Complete Phase 1 (Setup) and Phase 2 (Foundational)
2. **Once Foundational completes**:
   - Dev A: Phase 3 (US1: Add/View) → T020-T032
   - Dev B: Phase 4 (US5: Navigation) → T033-T039
   - Dev C: Phase 5 (US2: Mark Complete) → T040-T048
3. **Then sequentially**:
   - Any dev: Phase 6 (US3: Update) → T049-T055
   - Any dev: Phase 7 (US4: Delete) → T056-T062
4. **Together**: Phase 8 (Polish) → T063-T080

Stories integrate cleanly because each is independently testable.

---

## TDD Workflow (Constitution Requirement)

### Red-Green-Refactor Cycle

For EVERY implementation task:

1. **RED**: Write test FIRST (tasks labeled with "Write unit tests..." or "Write integration test...")
   ```bash
   # Example: T020
   pytest tests/unit/test_todo_service.py::test_add_todo_success
   # EXPECTED: Test FAILS (function doesn't exist yet)
   ```

2. **GREEN**: Implement minimal code to pass
   ```bash
   # Example: T025 (implement add_todo)
   # Write just enough code to make T020-T021 pass
   pytest tests/unit/test_todo_service.py
   # EXPECTED: Tests PASS
   ```

3. **REFACTOR**: Improve code without breaking tests
   ```bash
   # Clean up, add docstrings, optimize
   pytest  # Still pass
   ```

4. **CHECKPOINT**: Move to next task

### Test Task Indicators

- Tasks starting with "Write unit tests..." → TDD Red phase
- Tasks starting with "Write integration test..." → TDD Red phase
- Tasks starting with "Implement..." → TDD Green phase (tests already exist and fail)

### Coverage Validation

After implementing each user story:

```bash
pytest --cov=todo_app --cov-report=term-missing
# Target: >90% coverage
# Critical paths (add, list, complete): 100% coverage
```

---

## Notes

- **[P] marker**: Task can run in parallel with other [P] tasks (different files, no dependencies)
- **[Story] label**: Maps task to user story for traceability (US1=Story 1, etc.)
- **TDD**: Tests written FIRST (Red), implementation SECOND (Green), refactor THIRD
- **Independent Stories**: Each user story is completely independently testable
- **Checkpoints**: Stop after each user story phase to validate independently
- **Constitution**: >90% test coverage required, no external runtime dependencies, PEP 8 compliant
- **File Paths**: Every task includes specific file path for clarity
- **Commit Strategy**: Commit after each task or logical group (e.g., after tests pass)

---

## Task Summary

- **Total Tasks**: 80
- **Phase 1 (Setup)**: 6 tasks (T001-T006)
- **Phase 2 (Foundational)**: 13 tasks (T007-T019)
- **Phase 3 (US1: Add/View)**: 13 tasks (T020-T032)
- **Phase 4 (US5: Navigation)**: 7 tasks (T033-T039)
- **Phase 5 (US2: Complete)**: 9 tasks (T040-T048)
- **Phase 6 (US3: Update)**: 7 tasks (T049-T055)
- **Phase 7 (US4: Delete)**: 7 tasks (T056-T062)
- **Phase 8 (Polish)**: 18 tasks (T063-T080)

**Parallel Opportunities**: 41 tasks marked [P] can run in parallel within their phase
**MVP Scope**: Phases 1-3 (32 tasks) = Minimal working todo app
**Full Feature Set**: Phases 1-7 (62 tasks) = All CRUD operations complete
**Production Ready**: All 80 tasks = Polished, tested, documented application
