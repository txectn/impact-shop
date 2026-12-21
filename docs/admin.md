# Admin Documentation

The `accounts` app registers its models with Django's admin site using **Django Unfold** for an improved admin interface.

The admin dashboard is available at:

```text
/admin/
```

## 1. Registered Models

| Model | Admin Class | Notes |
|---|---|---|
| `User` | `CustomUserAdmin` | Extends `DjangoUserAdmin` and Unfold `ModelAdmin`. |
| `Profile` | `ProfileAdmin` | Extends Unfold `ModelAdmin`. |
| `Group` | `CustomGroupAdmin` | Default `Group` admin re-registered with Unfold styling. |
| `Address` | Not registered standalone | Viewable only as an inline on `Profile`. |

## 2. User Admin

Move your existing User Admin documentation here:

- List display
- Ordering
- Search fields
- Edit fieldsets
- Add fields
- Read-only fields
- Custom forms

## 3. Profile Admin

Move your existing Profile Admin configuration and management details here.

## 4. Group Admin

Move your existing Group Admin configuration and management details here.

## 5. Address Management

Move your existing Address inline configuration and management details here.

