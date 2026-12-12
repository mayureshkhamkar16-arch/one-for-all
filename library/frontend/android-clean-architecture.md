---
name: android-clean-architecture
description: Structures Android apps into UI, domain and data layers with Jetpack Compose, ViewModels, Flow, Hilt and Room so features stay testable.
category: frontend
triggers: [android architecture, clean architecture android, viewmodel stateflow, hilt, room database, jetpack compose app, android modules]
agents: [mobile-master, archify, deep-modules]
---
# Android Clean Architecture

You get an Android app with unidirectional data flow: Compose UI renders immutable state from ViewModels, which call use cases and repositories that own data sources.

## When to use
- Starting an Android app with Jetpack Compose.
- Activities or composables talk directly to Retrofit or Room.
- State is lost on rotation or process death.
- Splitting a growing app into feature modules.

## Steps
1. Define layers:
   - UI: composables and ViewModels.
   - Domain (optional, add when logic is shared or complex): use cases and pure Kotlin models.
   - Data: repositories that combine remote (Retrofit or Ktor) and local (Room, DataStore) sources.
2. Make the repository the single source of truth: expose `Flow` from Room, refresh from network, and write results to the database.
3. Expose UI state from ViewModels as one immutable `StateFlow`:
   ```kotlin
   data class OrdersUiState(val loading: Boolean = false, val items: List<Order> = emptyList(), val error: String? = null)
   @HiltViewModel
   class OrdersViewModel @Inject constructor(repo: OrdersRepository) : ViewModel() {
     val state = repo.orders()
       .map { OrdersUiState(items = it) }
       .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), OrdersUiState(loading = true))
   }
   ```
4. Collect in Compose with `collectAsStateWithLifecycle()` and pass plain state plus event lambdas down to stateless composables.
5. Inject dependencies with Hilt (`@HiltAndroidApp`, `@AndroidEntryPoint`, `@Module` with `@Provides` or `@Binds`), and inject `CoroutineDispatcher` so tests can replace it.
6. Survive process death: store small screen state in `SavedStateHandle`; reload data from the repository.
7. Handle one-off events (navigation, snackbars) as state the UI consumes, or a `Channel` collected in a lifecycle-aware way.
8. Modularize when the app grows: `:core:data`, `:core:ui`, `:feature:orders`, with feature modules depending on core, not on each other. Use Gradle convention plugins for shared build config.
9. Use Navigation Compose with type-safe routes.
10. Test: ViewModels with `kotlinx-coroutines-test` (`runTest`) and fake repositories, Flows with Turbine, Room with an in-memory database, and UI with Compose test rules.
11. Use Baseline Profiles and check startup with Macrobenchmark for release builds.

## Checks (done when)
- Composables never call repositories, DAOs or network clients directly.
- Each screen has one immutable UI state type exposed as `StateFlow`.
- Rotation and process death restore the screen without data loss.
- ViewModel and repository tests run on the JVM without an emulator.
- Feature modules have no dependencies on each other.

## Pitfalls
- Collecting flows with `collectAsState` ignores lifecycle and wastes work in the background; use the lifecycle-aware version.
- Exposing `MutableStateFlow` publicly lets the UI mutate state; expose read-only types.
- Use cases that only forward one call add layers without value; add domain when it earns its place.
- Hard-coding `Dispatchers.IO` makes tests slow and flaky; inject dispatchers.
- Passing `Context` or Views into ViewModels leaks memory.
