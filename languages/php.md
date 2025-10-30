# 🐘 PHP Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** PHP 8.2+

---

## 🎯 Language Info

- **Name:** PHP (Hypertext Preprocessor)
- **Version:** 8.2+ (8.3 recommended)
- **Paradigm:** Multi-paradigm (OOP, Procedural, Functional)
- **Type System:** Dynamic with gradual typing (type hints)
- **Package Manager:** Composer
- **Server:** PHP-FPM, Apache mod_php, built-in server

---

## 🔍 Detection

### File Extensions
```
.php       - PHP source files
.phar      - PHP Archive
.phtml     - PHP template files
```

### Build Files
```
composer.json    - Dependency configuration
composer.lock    - Dependency lock file
phpunit.xml      - PHPUnit configuration
.php-cs-fixer    - Code style configuration
phpstan.neon     - Static analysis config
psalm.xml        - Psalm configuration
```

### Project Patterns
```
app/                ← Application code
  Console/          ← CLI commands
  Http/             ← HTTP layer
    Controllers/    ← Controllers
    Middleware/     ← Middleware
  Models/           ← Eloquent models
  
config/             ← Configuration files
routes/             ← Route definitions
database/           ← Migrations & seeders
resources/          ← Views and assets
tests/              ← Tests
  Feature/          ← Feature tests
  Unit/             ← Unit tests
  
public/             ← Public web root
  index.php         ← Entry point
```

---

## 🎨 Frameworks

### Laravel

**Detection:**
```php
// Detection markers:
- artisan file
- bootstrap/app.php
- app/Http/Kernel.php
- Illuminate namespace usage
- Route::get(), Route::post()
- Schema::create()
```

**Common Patterns:**
```php
// Routes
Route::get('/users', [UserController::class, 'index']);
Route::post('/users', [UserController::class, 'store']);

// Controllers
class UserController extends Controller {
    public function index() { }
}

// Models
class User extends Model {
    protected $fillable = ['name', 'email'];
}

// Migrations
Schema::create('users', function (Blueprint $table) {
    $table->id();
    $table->timestamps();
});
```

### Symfony

**Detection:**
```php
// Detection markers:
- bin/console
- config/bundles.php
- symfony.lock
- Symfony namespace usage
- #[Route] attributes
```

### WordPress

**Detection:**
```php
// Detection markers:
- wp-config.php
- wp-content/
- wp-includes/
- add_action(), add_filter()
- get_option(), update_option()
```

---

## ✅ Good Code Examples

### 1. Type Declarations and Strict Types

**Good:**
```php
<?php

declare(strict_types=1);

namespace App\Services;

class UserService
{
    public function createUser(string $name, string $email, int $age): User
    {
        if ($age < 18) {
            throw new InvalidArgumentException('User must be 18 or older');
        }
        
        return User::create([
            'name' => $name,
            'email' => $email,
            'age' => $age,
        ]);
    }
    
    public function findUserById(int $id): ?User
    {
        return User::find($id);
    }
}
```

**Why it's good:**
- `declare(strict_types=1)` enforces type safety
- Full type hints on parameters and return types
- Uses nullable return type (`?User`) appropriately
- Proper exception throwing with type hint

---

### 2. Dependency Injection

**Good:**
```php
<?php

namespace App\Controllers;

use App\Repositories\UserRepository;
use App\Services\EmailService;

class UserController extends Controller
{
    public function __construct(
        private readonly UserRepository $users,
        private readonly EmailService $email
    ) {}
    
    public function store(Request $request): JsonResponse
    {
        $user = $this->users->create($request->validated());
        $this->email->sendWelcome($user);
        
        return response()->json($user, 201);
    }
}
```

**Why it's good:**
- Constructor injection for dependencies
- Readonly properties (PHP 8.1+)
- Clear separation of concerns
- Testable design

---

### 3. Eloquent Query Builder (Laravel)

**Good:**
```php
<?php

namespace App\Repositories;

use App\Models\User;
use Illuminate\Database\Eloquent\Collection;

class UserRepository
{
    public function getActiveUsers(int $limit = 10): Collection
    {
        return User::query()
            ->where('status', 'active')
            ->with('profile', 'posts')
            ->latest()
            ->limit($limit)
            ->get();
    }
    
    public function searchUsers(string $query): Collection
    {
        return User::query()
            ->where('name', 'like', "%{$query}%")
            ->orWhere('email', 'like', "%{$query}%")
            ->get();
    }
}
```

**Why it's good:**
- Uses query builder instead of raw SQL
- Eager loading to prevent N+1 queries
- Encapsulated in repository pattern
- Type-hinted return values

---

### 4. Request Validation (Laravel)

**Good:**
```php
<?php

namespace App\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;

class StoreUserRequest extends FormRequest
{
    public function authorize(): bool
    {
        return $this->user()->can('create-users');
    }
    
    public function rules(): array
    {
        return [
            'name' => ['required', 'string', 'max:255'],
            'email' => ['required', 'email', 'unique:users'],
            'password' => ['required', 'string', 'min:8', 'confirmed'],
            'age' => ['required', 'integer', 'min:18'],
        ];
    }
    
    public function messages(): array
    {
        return [
            'age.min' => 'Users must be at least 18 years old.',
        ];
    }
}
```

**Why it's good:**
- Validation logic separated from controller
- Authorization check included
- Custom error messages
- Reusable across application

---

### 5. Middleware Usage

**Good:**
```php
<?php

namespace App\Http\Middleware;

use Closure;
use Illuminate\Http\Request;

class EnsureUserHasRole
{
    public function handle(Request $request, Closure $next, string $role): mixed
    {
        if (!$request->user()->hasRole($role)) {
            abort(403, 'Insufficient permissions');
        }
        
        return $next($request);
    }
}

// Route usage
Route::middleware(['auth', EnsureUserHasRole::class.':admin'])
    ->group(function () {
        Route::get('/admin/users', [AdminController::class, 'users']);
    });
```

**Why it's good:**
- Clear separation of concerns
- Reusable across routes
- Proper type hints
- Clean syntax for route protection

---

## ❌ Bad Code Examples

### 1. SQL Injection Vulnerability

**Bad:**
```php
<?php

// ❌ NEVER DO THIS - SQL Injection!
function getUserByEmail($email) {
    $query = "SELECT * FROM users WHERE email = '$email'";
    return mysqli_query($conn, $query);
}

// Attacker can input: ' OR '1'='1
```

**Why it's bad:**
- Direct SQL injection vulnerability
- No input sanitization
- No prepared statements
- Security risk

**Better:**
```php
<?php

// ✅ Use prepared statements
function getUserByEmail(PDO $pdo, string $email): ?array
{
    $stmt = $pdo->prepare('SELECT * FROM users WHERE email = :email');
    $stmt->execute(['email' => $email]);
    return $stmt->fetch() ?: null;
}

// Or use Eloquent ORM
function getUserByEmail(string $email): ?User
{
    return User::where('email', $email)->first();
}
```

---

### 2. No Type Declarations

**Bad:**
```php
<?php

// ❌ No type hints, unclear intent
function processUser($user) {
    $name = $user['name'];
    $age = $user['age'];
    
    if ($age > 18) {
        return $name;
    }
    return null;
}
```

**Why it's bad:**
- No type safety
- Unclear what $user should be
- No IDE autocomplete
- Runtime errors likely

**Better:**
```php
<?php

declare(strict_types=1);

// ✅ Clear types and intent
function processUser(array $user): ?string
{
    if (($user['age'] ?? 0) > 18) {
        return $user['name'] ?? null;
    }
    return null;
}

// Even better with objects
function processUser(User $user): ?string
{
    return $user->age > 18 ? $user->name : null;
}
```

---

### 3. Global Variables and State

**Bad:**
```php
<?php

// ❌ Global state everywhere
global $db, $user, $config;

function saveUser($name) {
    global $db, $user;
    $db->insert('users', ['name' => $name]);
}
```

**Why it's bad:**
- Hard to test
- Hidden dependencies
- Tight coupling
- Not thread-safe

**Better:**
```php
<?php

// ✅ Dependency injection
class UserService
{
    public function __construct(
        private readonly Database $db
    ) {}
    
    public function saveUser(string $name): void
    {
        $this->db->insert('users', ['name' => $name]);
    }
}
```

---

### 4. Echo in Business Logic

**Bad:**
```php
<?php

// ❌ Output mixed with logic
function calculateTotal($items) {
    $total = 0;
    foreach ($items as $item) {
        $total += $item['price'];
        echo "Adding {$item['name']}: {$item['price']}<br>";
    }
    echo "Total: $total<br>";
    return $total;
}
```

**Why it's bad:**
- Cannot test output
- Cannot use in API
- Violates single responsibility
- Hard to maintain

**Better:**
```php
<?php

// ✅ Return data, let view handle display
function calculateTotal(array $items): array
{
    $details = [];
    $total = 0;
    
    foreach ($items as $item) {
        $details[] = [
            'name' => $item['name'],
            'price' => $item['price'],
        ];
        $total += $item['price'];
    }
    
    return [
        'details' => $details,
        'total' => $total,
    ];
}
```

---

### 5. Suppressing Errors with @

**Bad:**
```php
<?php

// ❌ Hiding errors with @
function readFile($path) {
    $content = @file_get_contents($path);
    return $content;
}
```

**Why it's bad:**
- Silent failures
- Hard to debug
- Lost error information
- Poor error handling

**Better:**
```php
<?php

// ✅ Proper exception handling
function readFile(string $path): string
{
    if (!file_exists($path)) {
        throw new FileNotFoundException("File not found: {$path}");
    }
    
    $content = file_get_contents($path);
    
    if ($content === false) {
        throw new RuntimeException("Failed to read file: {$path}");
    }
    
    return $content;
}
```

---

## 📋 Best Practices

### Type Safety
- **Always use `declare(strict_types=1)`** at the top of files
- **Add type hints** to all function parameters and return types
- **Use union types** (PHP 8.0+) when appropriate
- **Leverage readonly** properties (PHP 8.1+)
- **Use enums** (PHP 8.1+) instead of class constants

### Security
- **Use prepared statements** for all database queries
- **Validate all user input** before processing
- **Use CSRF protection** on forms
- **Implement proper authentication** (Laravel Sanctum, Passport)
- **Never trust user input**, always sanitize

### Laravel Specific
- **Use Eloquent** instead of raw queries
- **Eager load** relationships to prevent N+1 queries
- **Use Form Requests** for validation
- **Leverage middleware** for cross-cutting concerns
- **Use service providers** for dependency registration

### Code Organization
- **Follow PSR-12** coding standards
- **Use namespaces** properly
- **Single Responsibility Principle** for classes
- **Repository pattern** for data access
- **Service layer** for business logic

### Testing
- **Write PHPUnit tests** for all critical code
- **Use factories** for test data (Laravel)
- **Mock external dependencies**
- **Test edge cases** and error conditions
- **Aim for 80%+ coverage**

---

## 🔍 Analysis Rules

### Code Quality Checks

1. **Security**
   - Check for: SQL injection vulnerabilities
   - Look for: Unvalidated user input
   - Validate: CSRF protection implementation

2. **Type Safety**
   - Check for: Missing type declarations
   - Look for: `strict_types` declaration
   - Validate: Proper use of nullable types

3. **N+1 Query Problems**
   - Check for: Queries inside loops
   - Look for: Missing eager loading
   - Validate: Query count in tests

4. **Code Style**
   - Check for: PSR-12 violations
   - Look for: Consistent naming conventions
   - Validate: Proper namespace usage

5. **Error Handling**
   - Check for: Suppressed errors with `@`
   - Look for: Proper exception handling
   - Validate: Meaningful error messages

---

## 📊 Example Analysis

### Before (Poor Code)
```php
<?php

// Many issues
function getUsers($status) {
    global $db;
    $query = "SELECT * FROM users WHERE status = '$status'";
    $result = @mysqli_query($db, $query);
    while ($row = mysqli_fetch_assoc($result)) {
        echo $row['name'] . '<br>';
    }
}
```

**Issues:**
- SQL injection vulnerability
- Global variable usage
- Error suppression with @
- Echo in business logic
- No type hints
- No strict types

### After (Good Code)
```php
<?php

declare(strict_types=1);

namespace App\Repositories;

use App\Models\User;
use Illuminate\Database\Eloquent\Collection;

class UserRepository
{
    public function getUsersByStatus(string $status): Collection
    {
        return User::query()
            ->where('status', $status)
            ->get();
    }
}
```

**Improvements:**
- Uses Eloquent ORM (prevents SQL injection)
- Dependency injection ready
- Full type hints
- Strict types enabled
- Returns data instead of echoing
- Follows repository pattern

---

## 🚀 Quick Commands

```bash
# Create new Laravel project
composer create-project laravel/laravel my-project

# Install dependencies
composer install

# Run development server
php artisan serve

# Run tests
php artisan test
./vendor/bin/phpunit

# Create migration
php artisan make:migration create_users_table

# Create model
php artisan make:model User -m

# Create controller
php artisan make:controller UserController

# Run migrations
php artisan migrate

# Static analysis
./vendor/bin/phpstan analyse
./vendor/bin/psalm

# Code style fix
./vendor/bin/php-cs-fixer fix
```

---

## 📚 Recommended Resources

- **Laravel Documentation**: https://laravel.com/docs
- **PHP The Right Way**: https://phptherightway.com/
- **PSR Standards**: https://www.php-fig.org/psr/
- **Laracasts**: Video tutorials
- **PHPStan**: Static analysis tool

---

**Generated with AGOY Agent v2.3.0**
