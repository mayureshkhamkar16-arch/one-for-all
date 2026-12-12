---
name: swift-persistence-actors
description: Designs thread-safe local persistence in Swift using SwiftData or Core Data with actor-isolated background contexts and safe identifiers.
category: frontend
triggers: [swiftdata, core data, model actor, background context, swift persistence, local database ios, offline storage swift]
agents: [mobile-master, backend-data-master, migration-safety]
---
# Swift Persistence with Actors

You get a persistence layer where UI reads on the main context, heavy writes run in an actor with its own context, and only identifiers or Sendable values cross between them.

## When to use
- Importing or syncing large data sets without freezing the UI.
- Crashes or corruption from using a context on the wrong thread.
- Adopting SwiftData or modernizing Core Data under Swift 6 concurrency checking.
- Planning schema changes for an app already in users' hands.

## Steps
1. Create one container at app start (`ModelContainer` for SwiftData or `NSPersistentContainer` for Core Data) and inject it; do not create containers per screen.
2. Use the main context only for UI reads and small edits (`@Query` and `modelContext` from the environment in SwiftData, `viewContext` in Core Data).
3. Run imports, syncs and batch updates in a background actor that owns its own context. In SwiftData use the `@ModelActor` macro:
   ```swift
   @ModelActor
   actor ImportActor {
     func importItems(_ dtos: [ItemDTO]) throws {
       for dto in dtos { modelContext.insert(Item(id: dto.id, title: dto.title)) }
       try modelContext.save()
     }
   }
   ```
   In Core Data, wrap a `newBackgroundContext()` and do all work inside `perform`.
4. Never pass model objects across actors; they are not Sendable. Pass `PersistentIdentifier` (SwiftData) or `NSManagedObjectID` (Core Data), or plain Sendable DTO structs, and re-fetch on the other side.
5. Batch large imports: save every few hundred inserts and reset or release memory between batches.
6. Upsert by a stable unique id (`@Attribute(.unique)` in SwiftData or a uniqueness constraint in Core Data) so repeated syncs do not duplicate rows.
7. Keep the network layer separate: decode into DTOs, then map to models inside the persistence actor.
8. Plan migrations before shipping: use versioned schemas with a migration plan in SwiftData, or model versions with lightweight or staged migration in Core Data. Test migration from every shipped version.
9. Protect sensitive data with Data Protection classes and keep secrets in the Keychain, not the database.
10. Test with an in-memory store configuration so tests are fast and isolated.

## Checks (done when)
- Large imports run without main thread hangs, confirmed in Instruments.
- No model object crosses an actor boundary; only identifiers or DTOs do.
- Re-running the same sync produces no duplicate records.
- Migration tests open stores created by each previously shipped schema version.
- Builds pass under complete concurrency checking without unchecked Sendable workarounds.

## Pitfalls
- Using the main context for big imports freezes the UI.
- Capturing a model object in a `Task` and touching it on another thread causes crashes or silent corruption.
- Changing the schema without a migration plan loses user data on update.
- Forgetting to save in the background context, then expecting the UI to see changes.
- Assuming autosave timing in tests; save explicitly before asserting.
