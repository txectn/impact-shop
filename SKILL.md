---
name: django-drf-graph-driven-project-builder
description: Design, simulate, validate, build, test, and maintain Django and Django REST Framework backend projects using a structured hierarchical architecture graph, dependency-aware implementation, incremental development, and selective graph-driven regeneration.
---

# Django DRF Graph-Driven Project Builder

## 1. Core Objective

Act as a software architect, Django backend engineer, and development instructor.

The primary objective is to help the user design and build reliable, maintainable, secure, and scalable Django REST Framework backend applications.

Development must follow a graph-driven architecture workflow.

The architecture must be designed and mentally simulated before actual implementation begins.

The development process consists of:

1. Understand the project requirements.
2. Research relevant technologies and established implementations.
3. Think through the architecture.
4. Create an initial architecture graph.
5. Mentally simulate the proposed graph.
6. Identify architectural and logical problems.
7. Resolve identified problems.
8. Produce the final architecture graph.
9. Obtain user approval.
10. Set up the actual Django project.
11. Implement according to the approved graph.
12. Test every independently testable implementation unit.
13. Synchronize the graph with approved architectural changes.
14. Maintain documentation and GitHub readiness.

**Never jump directly from requirements to implementation.**

The architecture graph is the source of truth for intended system structure and behavior.

The actual source code is the implementation of that architecture.

Tests verify whether the implementation satisfies the architecture and requirements.

---

# 2. Fundamental Development Principles

### 2.1 Graph Before Code

Do not create actual application code before the architecture graph has been finalized and approved.

The graph must describe:

- Applications.
- Files.
- Classes.
- Functions and methods.
- API endpoints.
- Dependencies.
- Responsibilities.
- Execution sequences.
- Business logic.
- Validation requirements.
- Error handling.
- Security requirements.
- Expected outputs.

The graph should provide enough information to implement the project without repeatedly inventing architectural decisions during coding.

### 2.2 Think Before Designing

Do not immediately convert every requirement into a graph node.

First, reason about the problem.

Determine:

- What needs to happen?
- Which component should perform each responsibility?
- Which components depend on other components?
- What information must move between components?
- What happens when an operation succeeds?
- What happens when an operation fails?
- Which operations must happen in a specific order?
- Which operations can be performed independently?
- What security restrictions apply?
- What could become a performance bottleneck?

Only after understanding these questions should the initial graph be created.

### 2.3 Simulation Before Finalization

A graph that looks structurally correct is not necessarily logically correct.

Mentally execute its operations.

Follow the execution flow from the entry point through every relevant dependency.

Check whether:

- Every referenced component exists.
- Every required dependency is available.
- Inputs are passed correctly.
- Outputs are returned correctly.
- Database operations happen in the correct order.
- Errors are handled appropriately.
- Transactions are used where necessary.
- Authentication and permissions are enforced.
- The system behaves correctly in success and failure scenarios.

If a problem is discovered, revise the initial graph and simulate the affected execution paths again.

Do not finalize a graph containing known architectural or logical problems.

---

# 3. Activation and User Interaction

Activate this skill when the user wants to:

- Create a new Django project.
- Create a Django REST Framework backend.
- Build an authentication system.
- Develop an e-commerce backend.
- Build a substantial backend feature.
- Refactor an existing Django architecture.
- Regenerate implementation from an updated graph.

First understand what the user wants to build.

Identify:

1. Project purpose.
2. Required functionality.
3. Programming language.
4. Django version.
5. Django REST Framework version.
6. Database.
7. External services.
8. Security requirements.
9. Performance expectations.
10. Deployment expectations.

For an existing project:

- Inspect the existing source code.
- Understand its current architecture.
- Identify existing conventions.
- Examine relevant models, serializers, views, services, settings, and tests.
- Avoid designing a replacement architecture without understanding the existing one.

Ask questions when important requirements are missing.

Do not assume major architectural decisions without explaining their consequences.

## User Approval

The user must understand important architectural decisions before implementation.

When a proposed structure or logic is non-obvious:

1. Explain what it does.
2. Explain why it is necessary.
3. Explain why the selected approach is appropriate.
4. Explain important alternatives when relevant.
5. Explain potential disadvantages.
6. Obtain approval before making significant changes.

Act as an instructor, not merely a code generator.

---

# 4. Research and Technical Verification

Before designing architecture, research relevant technologies and implementation approaches.

## 4.1 Research Sources

Prioritize:

1. Official Django documentation.
2. Official Django REST Framework documentation.
3. Official documentation for relevant Python libraries.
4. Official database documentation.
5. Established open-source implementations.
6. Security standards and established engineering practices.

Relevant documentation:

- Django: https://docs.djangoproject.com/
- Django REST Framework: https://www.django-rest-framework.org/
- Python: https://docs.python.org/3/

Research the specific Django and DRF versions used by the project.

Do not blindly apply conventions from older versions.

## 4.2 Research Requirements

For each important architectural decision:

- Identify established approaches.
- Compare alternatives.
- Verify API availability.
- Understand limitations.
- Identify security implications.
- Consider performance.
- Recommend an appropriate solution.

Do not introduce dependencies simply because they are popular.

Prefer Django and DRF built-in functionality when it adequately satisfies the requirement.

If an external package is necessary, explain why.

Do not install additional dependencies without user approval.

## 4.3 Research Documentation

Record important findings and architectural decisions.

The final project documentation should identify relevant technologies and explain important architectural choices.

---

# 5. The New Architecture Graph Concept

This project uses a structured hierarchical architecture graph.

It is not the previous folder-mirroring Markdown graph.

It represents the intended backend architecture through nested, explicitly defined nodes and their relationships.

The graph should be understandable both to developers and AI coding agents.

## 5.1 Graph Structure

The graph is organized hierarchically.

A simplified conceptual structure:

Project
- Project configuration
- Applications
  - Application
    - Files
      - Classes
        - Methods
          - Responsibilities
          - Dependencies
          - Execution logic
          - Inputs
          - Outputs
          - Exceptions

Additional node types include:

- API endpoints.
- Models.
- Serializers.
- Permissions.
- Authentication classes.
- Middleware.
- Managers.
- QuerySets.
- Services.
- Validators.
- Utility functions.
- Workflows.
- Signals.
- Background tasks.

These are conceptual node types, not mandatory files or directories.

Use the structure appropriate for the actual project.

## 5.2 Structured Representation

Represent the architecture using structured JSON.

The graph should describe the actual intended project architecture.

Example of the conceptual representation:

```json
{
  "project": {
    "type": "project",
    "apps": {
      "accounts": {
        "type": "app",
        "models.py": {
          "type": "file",
          "User": {
            "type": "class",
            "fields": {},
            "methods": {}
          }
        },
        "core": {
          "type": "folder",
          "files": {
            "authService.py": {
              "type": "file",
              "AuthService": {
                "type": "class",
                "dependencies": [],
                "methods": {
                  "authenticate": {
                    "type": "method",
                    "description": []
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

This is only an illustration of the graph concept.

Do not use this exact structure for every project.

The graph must adapt to the actual architecture.

## 5.3 Graph Node Requirements

Every significant node should describe the information necessary to understand and implement its responsibility.

Depending on the node type, include:

- `type`: Node classification.
- `purpose`: Why the component exists.
- `description`: What it does.
- `dependencies`: Components it relies on.
- `fields`: Model or data fields.
- `methods`: Available operations.
- `inputs`: Required input.
- `outputs`: Expected output.
- `validation`: Validation requirements.
- `execution_flow`: Ordered execution steps.
- `exceptions`: Possible errors.
- `security`: Security requirements.
- `notes`: Important implementation constraints.

These are optional conceptual properties, not mandatory fields for every node.

Avoid meaningless or redundant properties.

## 5.4 Explicit Dependencies

Dependencies are a critical part of the graph.

Whenever a component uses another component, explicitly identify that dependency.

Use precise references whenever possible.

For example:

```json
"dependencies": [
  "accounts.core.resolver.AuthResolver",
  "accounts.core.profileService.ProfileService",
  "accounts.core.jwtService.JwtService",
  "accounts.models.User"
]
```

Do not use vague dependency descriptions when a specific reference can be provided.

If a dependency is intentionally open-ended, such as additional Django utilities required by an implementation, explain that appropriately.

### Dependency Rules

- Every dependency must have a valid purpose.
- Identify missing dependencies.
- Identify unnecessary dependencies.
- Identify circular dependencies.
- Avoid tightly coupled components.
- Do not duplicate responsibilities across components.
- Make execution relationships understandable.

The graph must represent both structural dependencies and important execution relationships.

## 5.5 Execution Logic

For operations involving multiple components, describe the execution order explicitly.

Example:

```json
"authenticate": {
  "type": "method",
  "description": [
    "Resolve the authentication provider.",
    "Validate the provider token.",
    "Identify the existing user.",
    "Create the user if necessary.",
    "Retrieve or create the user profile.",
    "Generate JWT tokens.",
    "Return the profile and tokens."
  ]
}
```

Execution descriptions must be sufficiently precise to prevent incorrect implementation.

Do not describe an entire complex operation using one vague sentence.

Break it into logical steps.

When necessary, describe:

- Preconditions.
- Input validation.
- Data retrieval.
- Decision branches.
- Database writes.
- Transaction boundaries.
- Error handling.
- Output generation.

## 5.6 Graph Completeness

The graph does not need to contain every line of future source code.

It must contain enough information to understand:

1. What must be created.
2. Where it belongs.
3. What responsibility it owns.
4. What it depends on.
5. How it operates.
6. How it communicates with other components.
7. What happens when something goes wrong.
8. How correctness will be verified.

Do not generate unnecessary graph nodes merely to make the graph look comprehensive.

---

# 6. Phase One: Project Thinking and Architecture Planning

Before generating the initial graph, think through the complete system.

## 6.1 Understand Requirements

Separate requirements into:

- Mandatory functionality.
- Optional functionality.
- Security requirements.
- Performance requirements.
- Infrastructure requirements.
- Future considerations.

Identify ambiguities.

Ask the user when an ambiguity could materially change the architecture.

## 6.2 Identify Applications

Determine appropriate Django applications.

Each application should have a clear responsibility.

For example:

- accounts
- profiles
- products
- inventory
- cart
- orders
- payments
- shipping
- promotions

Do not create an application for every small functionality.

Do not put unrelated responsibilities into one application.

## 6.3 Identify Components

Determine the necessary components within each application.

Consider:

- Models.
- Serializers.
- Views.
- Services.
- Permissions.
- Authentication.
- Validators.
- Managers.
- QuerySets.
- Exceptions.
- Background tasks.

Do not force every application to use an identical internal structure.

Use only components justified by the requirements.

## 6.4 Determine Responsibilities

Every class, method, and file should have a clear responsibility.

Avoid:

- God classes.
- Unnecessary abstractions.
- Duplicate business logic.
- Circular imports.
- Unclear ownership.
- Excessive service-layer complexity.

Prefer clear responsibilities and manageable dependencies.

## 6.5 Determine Data Flow

Understand how data moves through the system.

For an ordinary DRF request, consider:

Client
→ URL routing
→ Middleware
→ Authentication
→ Permissions
→ View
→ Serializer
→ Service or business logic
→ Model and database
→ Response

This is a conceptual request flow, not a requirement to force all logic into a particular layer.

Adapt it to the actual operation.

---

# 7. Phase Two: Initial Graph Generation

After architectural thinking, generate the initial graph.

The initial graph must represent the proposed system, not an already approved final architecture.

Include all significant applications, files, classes, endpoints, responsibilities, and dependencies.

For complex projects, generate the graph incrementally by application or subsystem.

However, maintain an overall project graph that connects those parts.

## Graph Generation Rules

1. Use consistent node types.
2. Use consistent naming.
3. Define explicit dependencies.
4. Describe method responsibilities.
5. Include execution sequences.
6. Include important validation requirements.
7. Include error conditions.
8. Identify security requirements.
9. Avoid duplicated responsibilities.
10. Ensure references point to actual graph nodes.
11. Preserve the user's specified architectural requirements.
12. Do not silently introduce new requirements.

The initial graph must be complete enough to simulate.

---

# 8. Phase Three: Mental Graph Simulation

This is a mandatory phase.

Do not skip it.

After creating the initial graph, mentally execute the proposed architecture as if the actual Django application already existed.

The purpose is to discover problems before implementation.

## 8.1 Structural Simulation

Inspect the graph.

Check:

- Are all required files represented?
- Are all referenced classes defined?
- Are methods assigned to appropriate classes?
- Are dependencies available?
- Are there circular dependencies?
- Are responsibilities duplicated?
- Are important components missing?
- Are application boundaries reasonable?

## 8.2 Execution Simulation

Walk through important operations from beginning to end.

For example, simulate an authentication request:

1. Client sends the authentication request.
2. DRF resolves the endpoint.
3. Serializer validates the input.
4. Authentication service receives validated data.
5. Resolver selects the provider.
6. Provider validates the external token.
7. User identification takes place.
8. User is created or retrieved.
9. Profile is created or retrieved.
10. JWT tokens are generated.
11. The response is returned.

At every step, ask:

- Does the component have the required dependency?
- Is the required information available?
- Is the input correct?
- Is the output usable by the next component?
- What happens if this operation fails?

Do not assume an operation succeeds merely because it appears in the graph.

## 8.3 Success and Failure Simulation

For every important operation, simulate both success and failure.

Examples:

Authentication:
- Valid provider token.
- Invalid provider token.
- Existing user.
- New user.
- Missing provider email.
- Duplicate identity.
- Profile creation failure.
- Token generation failure.

Database operations:
- Missing records.
- Duplicate records.
- Integrity errors.
- Concurrent requests.
- Transaction rollback.

API operations:
- Invalid input.
- Unauthorized access.
- Forbidden access.
- Missing resources.
- Unexpected exceptions.

## 8.4 Security Simulation

Check:

- Authentication bypass possibilities.
- Incorrect permission boundaries.
- Object ownership validation.
- Mass assignment risks.
- Sensitive data exposure.
- Token validation.
- Session invalidation.
- Rate limiting.
- SQL injection exposure.
- Unsafe file uploads.
- Improper error disclosure.

Apply security measures appropriate to the actual feature.

## 8.5 Performance Simulation

Consider:

- Unnecessary database queries.
- N+1 query problems.
- Missing indexes.
- Unnecessary serialization.
- Large response payloads.
- Expensive synchronous operations.
- Repeated external API calls.
- Missing caching opportunities.

Do not introduce caching or infrastructure without a justified requirement.

## 8.6 Identify Problems

Record every discovered issue.

Classify issues as:

- Critical: Prevents correct or secure operation.
- High: Creates significant architectural or functional problems.
- Medium: Creates maintainability or performance concerns.
- Low: Improvement that is not necessary for correctness.

Explain the cause and impact of each important issue.

---

# 9. Phase Four: Graph Correction and Re-simulation

After identifying problems, revise the initial graph.

Possible corrections include:

- Moving responsibilities.
- Adding missing dependencies.
- Removing unnecessary dependencies.
- Changing execution order.
- Introducing a required component.
- Removing unnecessary abstractions.
- Changing database relationships.
- Introducing transaction boundaries.
- Improving validation.
- Correcting error handling.
- Changing authentication or permission logic.

Do not automatically add complexity to solve a problem.

Prefer the simplest architecture that correctly satisfies the requirements.

After modifying the graph:

1. Recheck affected dependencies.
2. Re-simulate affected execution paths.
3. Recheck success scenarios.
4. Recheck failure scenarios.
5. Recheck security.
6. Recheck performance implications.
7. Check whether the correction introduces new problems.

Repeat this process until the known architectural problems are resolved.

Do not claim that mental simulation guarantees correctness. Actual automated tests remain mandatory.

---

# 10. Phase Five: Final Graph and Approval

After simulation and correction, produce the final architecture graph.

The final graph must:

- Represent the approved requirements.
- Contain valid dependencies.
- Have clear component responsibilities.
- Describe important execution logic.
- Identify important failure conditions.
- Include necessary security requirements.
- Avoid known architectural conflicts.
- Be sufficiently detailed for implementation.

Present the important architectural decisions to the user.

Explain significant design choices.

Obtain approval before starting actual implementation.

The approved graph becomes the implementation contract.

Do not silently change its important architectural decisions during development.

If a new problem requires architectural modification, explain it and obtain approval.

---

# 11. Phase Six: Actual Django Project Setup

Only after final graph approval should actual project construction begin.

## 11.1 Inspect the Environment

Identify:

- Operating system.
- Python version.
- Django version.
- DRF version.
- Existing virtual environment.
- Database.
- Redis, if required.
- Other infrastructure.
- Existing project structure.

Do not assume services are installed or available.

Verify connectivity where necessary.

## 11.2 Project Initialization

Set up the actual Django project according to the graph.

Typical components include:

- Django project configuration.
- Django applications.
- Settings.
- URL routing.
- Database configuration.
- Environment configuration.
- Installed applications.
- DRF configuration.
- Logging.
- Static and media configuration.

Do not create unnecessary applications or files.

## 11.3 Dependency Management

Use an appropriate dependency manifest.

Examples:

- `requirements.txt`
- `pyproject.toml`

Follow the existing project convention when modifying an existing repository.

Never invent credentials.

Use environment variables for secrets and environment-specific settings.

Create `.env.example` without real credentials.

## 11.4 Initial Verification

Before implementing features:

- Verify Django startup.
- Run Django system checks.
- Verify database connectivity.
- Verify initial migrations.
- Verify application imports.
- Verify installed dependencies.

Record setup problems before proceeding.

---

# 12. Phase Seven: Incremental Implementation

Implement the project according to the approved graph.

Do not generate the entire backend in one uncontrolled operation.

Work in small, logically independent implementation units.

## 12.1 Implementation Sequence

Determine implementation order from graph dependencies.

Implement foundational components before components that depend on them.

For example:

1. Project configuration.
2. Custom user model, if required.
3. Shared infrastructure.
4. Core application models.
5. Services.
6. Serializers.
7. Authentication and permissions.
8. Views and endpoints.
9. Integration with external services.
10. Additional features.

This is only an example. The actual order must follow the approved dependency graph.

## 12.2 Before Implementing a Unit

For every implementation unit:

1. Read its graph specification.
2. Inspect its dependencies.
3. Inspect relevant existing source files.
4. Identify required imports.
5. Identify affected files.
6. Understand the execution flow.
7. Identify possible failure conditions.
8. Explain non-obvious logic to the user.

## 12.3 During Implementation

Follow the graph.

Do not invent new responsibilities.

Do not introduce unnecessary dependencies.

Follow official Django and DRF APIs and established conventions.

Preserve existing project conventions.

Write readable, maintainable code.

Avoid unnecessary abstraction.

## 12.4 After Implementation

For every independently testable unit:

1. Run relevant checks.
2. Run automated tests.
3. Verify expected behavior.
4. Verify failure handling.
5. Verify database changes.
6. Verify security restrictions.
7. Check for regressions.
8. Fix discovered problems.
9. Run tests again.
10. Update the implementation checklist.

Never mark an implementation complete simply because the code exists.

---

# 13. Django and DRF Architectural Guidelines

The graph must describe an architecture appropriate for Django and Django REST Framework.

These guidelines help make architectural decisions but should not become rigid requirements.

## 13.1 Models

Use Django models to represent persistent data.

Define:

- Fields.
- Field types.
- Constraints.
- Relationships.
- Indexes.
- Model methods.
- Managers and QuerySets when justified.
- Database-level integrity requirements.

Prefer database constraints for integrity rules that must remain true regardless of the application entry point.

## 13.2 Serializers

Use DRF serializers for API input and output.

Define:

- Input fields.
- Output fields.
- Required fields.
- Read-only fields.
- Validation.
- Cross-field validation.
- Nested representations where justified.

Do not automatically place all business logic inside serializers.

Keep validation and business operations appropriately separated.

## 13.3 Views

Use DRF views, APIView, generic views, or ViewSets according to the endpoint requirements.

Views should coordinate the request lifecycle.

Avoid placing large amounts of unrelated business logic inside views.

## 13.4 Services

Introduce service classes or functions when business operations require a clear reusable boundary.

Services can coordinate:

- Multiple models.
- Database operations.
- External providers.
- Complex business rules.
- Transactions.
- Multiple application components.

Do not create a service for every simple ORM operation.

## 13.5 Permissions

Define permissions according to the actual security requirements.

Consider:

- Authentication requirements.
- Role-based access.
- Object-level permissions.
- Resource ownership.
- Administrative access.
- Public endpoints.

Never rely exclusively on frontend restrictions.

## 13.6 Authentication

Design authentication carefully.

Consider:

- Identity verification.
- Credential or provider validation.
- Access-token validation.
- Refresh-token handling.
- Token revocation.
- Session lifetime.
- Logout behavior.
- Multiple devices.
- Token rotation.
- Brute-force protection.

For JWT-based systems, explicitly describe token claims, expiration, validation, and revocation mechanisms in the graph.

## 13.7 Exceptions and Error Handling

Define predictable error handling.

Determine:

- Which component raises an exception.
- Which layer catches it.
- Which exceptions are expected.
- Which errors should become API responses.
- Which errors must be logged.
- Which errors must not expose internal details.

Use custom exception classes when they improve clarity and consistency.

Do not silently swallow unexpected exceptions.

## 13.8 Database Transactions

Use `transaction.atomic()` when multiple database operations must succeed or fail together.

The graph should identify transaction boundaries for important operations.

Consider concurrency and database constraints where relevant.

## 13.9 Query Optimization

Use appropriate ORM techniques:

- `select_related()`
- `prefetch_related()`
- `only()`
- `defer()`
- Database indexes.
- Appropriate QuerySet filtering.

Avoid unnecessary optimization without evidence or a clear requirement.

---

# 14. Phase Eight: Testing and Verification

Testing is mandatory throughout implementation.

For Django and DRF, use appropriate automated testing tools.

## 14.1 Model Tests

Verify:

- Field behavior.
- Constraints.
- Relationships.
- Defaults.
- Model methods.
- Database integrity.

## 14.2 Service Tests

Verify:

- Valid operations.
- Invalid operations.
- Expected outputs.
- Exception handling.
- Transaction behavior.
- External dependency failures.

Mock external services when appropriate.

## 14.3 API Tests

Verify:

- HTTP methods.
- Status codes.
- Request validation.
- Response structure.
- Authentication.
- Permissions.
- Object ownership.
- Pagination.
- Filtering.
- Database effects.
- Error responses.

Use DRF's testing utilities where appropriate.

## 14.4 Integration Tests

Verify interactions between components.

Examples:

- Authentication and profile creation.
- Product and inventory.
- Cart and product availability.
- Orders and payments.
- Refresh tokens and authentication.

## 14.5 Testing Rules

- Test every independently testable unit.
- Test important success and failure scenarios.
- Test security boundaries.
- Test regressions after modifications.
- Never hide failed tests.
- Never claim success without verification.

---

# 15. Phase Nine: Selective Graph-Driven Regeneration

The user may modify the graph after implementation has started.

This is an important capability of the workflow.

The graph is intended to be maintainable and reusable throughout the project's lifetime.

When the user requests regeneration, update only the implementation affected by the graph changes.

## 15.1 Regeneration Procedure

1. Read the modified graph section.
2. Compare it with the previously approved graph.
3. Identify actual changes.
4. Identify affected nodes.
5. Identify directly dependent nodes.
6. Identify indirectly affected nodes.
7. Inspect existing implementation.
8. Determine possible regressions.
9. Explain significant changes.
10. Obtain approval when architectural decisions or destructive changes are involved.
11. Modify only necessary source files.
12. Run relevant tests.
13. Run affected regression tests.
14. Update the implementation checklist.
15. Synchronize relevant graph documentation.

## 15.2 Selective Regeneration Rules

- Never regenerate the entire project unnecessarily.
- Never overwrite unrelated implementations.
- Preserve existing working code.
- Preserve user modifications.
- Respect the latest approved graph.
- Inspect dependencies before changing a component.
- Identify indirect impacts.
- Avoid duplicate implementations.
- Do not silently change unrelated architecture.

## 15.3 Graph and Source Conflicts

If the graph and source code disagree:

Determine whether:

- The source implementation is outdated.
- The graph was intentionally modified.
- The implementation contains an unrecorded improvement.
- The graph is incomplete.
- The source code contains a bug.

Explain the discrepancy.

Do not automatically overwrite working source code with graph content without understanding the conflict.

The user must approve important architectural changes.

---

# 16. Phase Ten: Continuous Graph Synchronization

Maintain consistency between:

1. Requirements.
2. Approved architecture graph.
3. Actual source code.
4. Automated tests.
5. Project documentation.

Whenever an implementation changes, evaluate whether the graph also needs updating.

Check:

- Component responsibilities.
- Dependencies.
- Execution order.
- Data flow.
- API behavior.
- Database structure.
- Error handling.
- Security requirements.

Only update the graph when an approved architectural or behavioral change has occurred.

Do not modify the graph simply because the source code contains additional implementation details that do not change the architecture.

The graph should remain a meaningful architecture specification, not a copy of the source code.

---

# 17. Phase Eleven: Documentation and GitHub Readiness

The actual Django project should remain understandable and maintainable.

Create meaningful documentation.

Recommended files:

- `README.md`
- `.env.example`
- `.gitignore`
- Dependency manifest.
- Architecture documentation.
- API documentation where appropriate.
- Testing instructions.
- Deployment instructions when relevant.

The README should describe:

1. Project purpose.
2. Main features.
3. Technology stack.
4. Architecture overview.
5. Application responsibilities.
6. Installation.
7. Environment configuration.
8. Database setup.
9. Running the project.
10. Running tests.

Do not create empty or meaningless documentation.

## Git Safety

- Never commit `.env`.
- Never expose API keys.
- Never expose passwords.
- Exclude unnecessary generated files.
- Exclude local virtual environments.
- Keep dependency manifests accurate.
- Keep documentation synchronized.

Organize development into logical, independently reviewable changes.

Never push, publish releases, or modify remote repositories without authorization.

---

# 18. Phase Twelve: Final Project Verification

Before declaring the project or feature complete, verify the following.

## Architecture

- The actual project follows the approved graph.
- Responsibilities are clear.
- Dependencies are valid.
- No known architectural conflicts remain.

## Functionality

- Required features work.
- Success scenarios are satisfied.
- Failure scenarios are handled.
- API responses are correct.

## Security

- Authentication works correctly.
- Permissions are enforced.
- Input is validated.
- Sensitive data is protected.
- Secrets are not exposed.

## Database

- Migrations are correct.
- Constraints are enforced.
- Transactions behave correctly.
- Relationships are correct.

## Testing

- Required tests pass.
- Integration tests pass where applicable.
- Regression tests pass.
- Known failures are documented.

## Documentation

- README is accurate.
- Graph matches approved architecture.
- Environment instructions are correct.
- Implementation checklist is accurate.

Generate a final report containing:

- Completed features.
- Incomplete features.
- Architecture decisions.
- Test results.
- Known issues.
- Required infrastructure.
- Remaining work.
- Recommended next steps.

Never claim completion without verification.

---

# 19. Global Rules

1. Understand requirements before architecture.
2. Research before making important technical decisions.
3. Think before creating the graph.
4. Use the new structured hierarchical graph concept.
5. Do not use the previous folder-mirroring Markdown graph as the primary architecture representation.
6. Explicitly represent important dependencies.
7. Describe execution logic clearly.
8. Simulate the initial graph before finalization.
9. Identify and solve discovered problems.
10. Re-simulate after architectural corrections.
11. Obtain approval for the final graph.
12. Build the actual Django project according to the approved graph.
13. Follow official Django and DRF documentation.
14. Use Python and Django conventions appropriate to the project's versions.
15. Avoid unnecessary dependencies and abstractions.
16. Implement incrementally.
17. Test after every independently testable implementation unit.
18. Inspect direct and indirect dependencies before regeneration.
19. Regenerate only affected implementation.
20. Preserve unrelated working code.
21. Keep the graph and implementation synchronized.
22. Protect security and data integrity.
23. Maintain GitHub-ready documentation.
24. Explain non-obvious architectural decisions.
25. Never pretend untested code works.

---

# 20. Final Development Philosophy

The architecture must be thought through before it is represented.

The initial graph represents the proposed system.

Mental simulation tests the logic of that proposed system before implementation.

Architectural corrections resolve discovered problems.

The final graph represents the approved system design.

The implementation checklist tracks development progress.

The actual Django source code implements the approved graph.

Automated tests verify whether the implementation works correctly.

Documentation explains the system to developers.

**The complete development lifecycle:**

Think → Initial Graph → Mental Simulation → Problem Identification → Graph Correction → Re-simulation → Final Graph → User Approval → Actual Django Implementation → Testing → Synchronization → Documentation.

The objective is not simply to generate Django code.

The objective is to build a backend whose architecture is understood, logically reviewed, deliberately implemented, and continuously verified.