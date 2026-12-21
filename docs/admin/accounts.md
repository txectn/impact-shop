# **Accounts App Admin**

The `accounts` app registers its models with Django's admin site using **Django Unfold** for an improved admin interface. The admin is available at `/admin/`.

## **Registered Models**

| Model     | Admin Class                   | Notes                                                   |
| --------- | ----------------------------- | ------------------------------------------------------- |
| `User`    | `CustomUserAdmin`             | Extends `DjangoUserAdmin` + Unfold `ModelAdmin`         |
| `Profile` | `ProfileAdmin`                | Extends Unfold `ModelAdmin`                             |
| `Group`   | `CustomGroupAdmin`            | Default `Group` admin re-registered with Unfold styling |
| `Address` | *(not registered standalone)* | Viewable only as an inline on `Profile`                 |

## **User Admin**

**List display:** `email`, `first_name`, `last_name`, `is_verified`, `is_staff`, `is_active`

**Ordering:** `email`

**Search fields:** `email`, `provider_uid`, `first_name`, `last_name`

### **Edit Fieldsets**

| Section           | Fields                                                                               |
| ----------------- | ------------------------------------------------------------------------------------ |
| Account           | `email`, `password`                                                                  |
| Personal info     | `first_name`, `last_name`                                                            |
| Permissions       | `is_active`, `is_staff`, `is_superuser`, `is_verified`, `groups`, `user_permissions` |
| Provider identity | `provider_uid`, `token_version`                                                      |
| Important dates   | `last_login`, `date_joined`                                                          |
| Record timestamps | `created_at`, `updated_at`                                                           |

### **Add Fields**

`email`, `password1`, `password2`, `is_staff`, `is_superuser`

### **Read-only Fields**

`created_at`, `updated_at`, `token_version`

### **Custom Forms**

- `CustomUserChangeForm` — extends Unfold's `UserChangeForm`, exposes all `User` fields.
- `CustomUserCreationForm` — extends Unfold's `UserCreationForm`, only asks for `email` (password is set via `password1`/`password2`).
- `AdminPasswordChangeForm` — Unfold's password-change form, wired via `change_password_form`.

### **What You Can Do**

- Search users by email, provider UID, or name.
- Edit personal info (`first_name`, `last_name`).
- Toggle `is_active`, `is_staff`, `is_superuser`, and `is_verified`.
- Assign groups and user permissions.
- Change user passwords.
- Inspect `provider_uid`, `token_version`, and timestamps (all read-only where applicable).

## **Group Admin**

Re-registers Django's built-in `Group` admin with Unfold's `ModelAdmin` mixin so the default Group admin uses the Unfold UI. No custom behavior beyond the base `GroupAdmin`.

## **Profile Admin**

**List display:** `user`, `first_name`, `last_name`, `phone_number`

**Search fields:** `user__email`, `first_name`, `last_name`, `phone_number`

**Read-only fields:** `created_at`, `updated_at`

**Inline:** `AddressInline` (read-only)

### **What You Can Do**

- Browse profiles by user email, name, or phone number.
- Edit `first_name`, `last_name`, and `phone_number`.
- View the profile's addresses inline (read-only).

## **Address Inline (on Profile)**

`AddressInline` is a `TabularInline` with `extra = 0`. It is intentionally locked down:

- `has_add_permission` → `False`
- `has_change_permission` → `False`
- `has_delete_permission` → `False`
- `can_delete = False`
- `show_change_link = False`
- `readonly_fields = ("created_at", "updated_at")`

Addresses are **view-only** inside the Profile admin. There is no standalone `Address` admin registration, so addresses cannot currently be created, edited, or deleted from the admin UI.

## **Notes**

- `token_version` is read-only in admin — it is managed by `JwtService` (incremented on logout-all).
- `is_verified` and `provider_uid` are editable in admin; confirm this is intended since both are normally provider-driven.
- No `list_filter` or `date_hierarchy` is configured on any admin; filters on `is_verified`, `is_staff`, `is_active` (User) and `user` (Profile) could be added if needed.
- `Address` has no standalone admin — registering an `AddressAdmin` or relaxing the inline permissions would enable address management from the admin.