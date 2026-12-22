# Interface Specification: [FEATURE NAME]

**Feature**: `[feature-short-name]`
**Created**: [DATE]
**Status**: Draft
**Spec**: [relative link to docs-tlf/specs/<feature-short-name>/spec.md]
**Plan**: [relative link to docs-tlf/planning/<feature-short-name>/plan.md]
**Surface Catalog**: [relative link to docs-tlf/planning/interaction-surfaces.md]
**Communication Standards**: [relative links to applicable decisions in docs-tlf/interaction-standards/, or status of the baseline for this feature]

## Interface Coverage

| Surface ID | Type | Users | Coverage | Included Scope | Deferred or Excluded Scope |
|------------|------|-------|----------|----------------|----------------------------|
| SURF-WEB-ADMIN | WEB | [roles] | FULL | [capabilities] | None |

Allowed coverage: `FULL`, `PARTIAL`, `DEFERRED`, `N/A`.

## Current-State Evidence

| Surface ID | Existing Route, Command, or Component | Evidence | Current Behavior |
|------------|---------------------------------------|----------|------------------|
| SURF-WEB-ADMIN | [path or identifier] | [screenshot or source path] | [current behavior] |

Remove this section only when every interaction is new and no existing interface is affected.

## Interaction Inventory

| Interaction ID | Surface ID | Kind | Change Type | Name | Entry Point |
|----------------|------------|------|-------------|------|-------------|
| INT-WEB-001 | SURF-WEB-ADMIN | SCREEN | NEW | [name] | [route/navigation] |

Allowed change types: `NEW`, `MODIFIED`, `REMOVED`, `UNCHANGED`.

## Interaction Details

### INT-WEB-001 — [Interaction Name]

**Surface**: SURF-WEB-ADMIN
**Surface Type**: WEB
**Change Type**: NEW
**Purpose**: [user outcome]
**Actors and Permissions**: [roles, visibility and authorization]
**Entry and Navigation**: [route, menu, deep link, prior and next destinations]
**Shared Layout**: [layout name](../../interaction-standards/components/layouts.md#layout-id)
**Content and Data**: [hierarchy, fields, values and source. Where applicable, link the formatting rule and describe what users see, can enter or can clear.]
**Actions and Behavior**: [actions, transitions, confirmations and destructive behavior]
**Validation and Feedback**: [client/server validation, message reference, field, row or summary, focus, fallback for unknown or incomplete errors, safe recovery and success feedback]
**Responsive/Adaptive Behavior**: [desktop, tablet, phone, orientation and input method]
**Accessibility**: [keyboard, focus, screen reader, contrast, reduced motion and touch target]
**Localization**: [message keys, formats, long text and RTL behavior]
**Components and Design System**: [reused/new components and token sources. For shared GUI components, link the usage guide or identify a documentation gap. Describe the capability, configuration and expected effect for this interaction.]
**Integration and Contracts**: [contract links, operations, payload fields consumed, applicable error codes or conditions, submitted context and row identity, stale response and cache policy. For conversions, cover unchanged and edited values and applicable machine-readable output.]
**Telemetry**: [events, properties and sensitive-data exclusions]
**Wireframe Requirement**: REQUIRED
**Wireframe**: [embedded diagram or relative path under wireframes/]

**States**:

| State | Expected Presentation | Available Actions | Transition/Exit |
|-------|-----------------------|-------------------|-----------------|
| initial | [behavior] | [actions] | [transition] |
| loading | [behavior or N/A — reason] | [actions] | [transition] |
| empty | [behavior or N/A — reason] | [actions] | [transition] |
| ready | [behavior] | [actions] | [transition] |
| processing | [behavior or N/A — reason] | [actions] | [transition] |
| success | [behavior or N/A — reason] | [actions] | [transition] |
| validation-error | [target, message and draft preservation or N/A — reason] | [correction] | [revalidation] |
| remote-error | [known effects, guidance and public support reference when available or N/A — reason] | [safe actions] | [recovery] |
| offline | [behavior or N/A — reason] | [actions] | [transition] |
| access-denied | [behavior or N/A — reason] | [actions] | [transition] |
| partial-stale | [confirmed, pending or outdated results or N/A — reason] | [check uncertain effects before retry] | [reconciliation] |

Duplicate the `### INT-*` section for each inventory item. Omit `Shared Layout` when the interaction uses a feature-specific composition or when there is no applicable shared layout. When a layout applies, link to its stable heading and describe the feature-specific regions, states and adaptations in the interaction detail.

## Cross-Surface Rules

### Navigation and Parity

[Shared navigation, handoff and intentional parity differences.]

### Shared Content and Terminology

[Canonical labels, messages and domain terms.]

### Shared Accessibility and Input

[Project-level rules applied across surfaces.]

## Traceability

| Interaction ID | User Stories | Functional Requirements | Success Criteria | Contracts |
|----------------|--------------|-------------------------|------------------|-----------|
| INT-WEB-001 | US-001 | FR-001 | SC-001 | ../../planning/<feature-short-name>/contracts/example.md |

## Wireframes

| Interaction ID | Requirement | Artifact | Notes |
|----------------|-------------|----------|-------|
| INT-WEB-001 | REQUIRED | wireframes/int-web-001.md | Low-fidelity layout |

## Validation Summary

- Coverage matrix reviewed: [yes/no]
- All inventory items detailed: [yes/no]
- Canonical states resolved: [yes/no]
- Required wireframes present: [yes/no]
- Accessibility requirements resolved: [yes/no]
- Contract mappings verified: [yes/no]
- Placeholders or open decisions remaining: [count]
