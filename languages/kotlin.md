# 🎨 Kotlin Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** Kotlin 1.9+ (2.0+ recommended)

---

## 🎯 Language Info

- **Name:** Kotlin
- **Version:** 1.9+ (Kotlin 2.0+ for latest features)
- **Paradigm:** Multi-paradigm (OOP, Functional)
- **Type System:** Static, null-safe
- **Package Manager:** Gradle, Maven
- **Platforms:** JVM, Android, Native, JS/WASM

---

## 🔍 Detection

### File Extensions
```
.kt    - Kotlin source
.kts   - Kotlin script
```

### Build Files
```
build.gradle.kts    - Gradle Kotlin DSL
settings.gradle.kts - Gradle settings
build.gradle        - Gradle Groovy (legacy)
pom.xml             - Maven
```

### Project Patterns
```
src/
  main/kotlin/       ← Kotlin source
    com/company/
  test/kotlin/       ← Tests
  androidTest/       ← Android instrumentation tests (if Android)
  
app/                 ← Android app module
  src/main/
    AndroidManifest.xml
    kotlin/
    res/
```

---

## 🎨 Frameworks

### Android (Jetpack Compose)

**Detection Markers:**
```kotlin
// File markers:
- AndroidManifest.xml
- build.gradle with Android plugin
- compose.ui dependencies

// Code markers:
import androidx.compose.runtime.*
import androidx.compose.material3.*

@Composable
fun MyScreen() { }
```

**Common Patterns:**
```kotlin
// MVVM Architecture
class MyViewModel : ViewModel() {
    private val _state = MutableStateFlow<UiState>(UiState.Loading)
    val state = _state.asStateFlow()
}

// Dependency Injection (Hilt)
@HiltViewModel
class MyViewModel @Inject constructor(
    private val repository: MyRepository
) : ViewModel()

// Composable
@Composable
fun MyScreen(
    viewModel: MyViewModel = hiltViewModel(),
    modifier: Modifier = Modifier
) {
    val state by viewModel.state.collectAsState()
}
```

---

### Spring Boot

**Detection Markers:**
```kotlin
// Dependencies:
- spring-boot-starter-web
- spring-boot-starter-data-jpa

// Code markers:
import org.springframework.boot.autoconfigure.SpringBootApplication
import org.springframework.web.bind.annotation.*

@SpringBootApplication
class Application

@RestController
@RequestMapping("/api")
class MyController
```

**Common Patterns:**
```kotlin
@RestController
@RequestMapping("/api/users")
class UserController(
    private val userService: UserService
) {
    @GetMapping
    fun getUsers(): List<User> = userService.findAll()
    
    @PostMapping
    fun createUser(@RequestBody user: User): User = 
        userService.create(user)
}

@Service
class UserService(
    private val userRepository: UserRepository
) {
    fun findAll(): List<User> = userRepository.findAll()
}
```

---

### Ktor

**Detection Markers:**
```kotlin
// Dependencies:
- ktor-server-core
- ktor-server-netty

// Code markers:
import io.ktor.application.*
import io.ktor.routing.*

fun Application.module() {
    routing {
        get("/") { }
    }
}
```

---

## 📝 Naming Conventions

### Functions and Properties
```kotlin
// camelCase
fun calculateTotalPrice(): Double { }
fun getUserById(id: Int): User? { }

val userName: String = "John"
val isActive: Boolean = true
```

### Classes and Interfaces
```kotlin
// PascalCase
class UserAccount { }
class PaymentProcessor { }
interface UserRepository { }
```

### Constants
```kotlin
// UPPER_SNAKE_CASE in companion object or top-level
companion object {
    const val MAX_RETRY_COUNT = 3
    const val DEFAULT_TIMEOUT_MS = 5000L
}

// Top-level
const val API_BASE_URL = "https://api.example.com"
```

### Files
```kotlin
// PascalCase, match main class name
UserAccount.kt        // contains class UserAccount
PaymentProcessor.kt   // contains class PaymentProcessor

// Extensions
UserExtensions.kt
StringUtils.kt
```

### Packages
```kotlin
// lowercase, no underscores
package com.company.myapp.feature
package com.company.myapp.data.repository
```

---

## ✅ Best Practices

### 1. Prefer `val` Over `var`
```kotlin
// ✅ Good: Immutable
val user = User("John", 25)
val list = listOf(1, 2, 3)

// ❌ Bad: Mutable when not needed
var user = User("John", 25)
var list = mutableListOf(1, 2, 3)
```

---

### 2. Null Safety
```kotlin
// ✅ Good: Safe call operator
val length = name?.length

// ✅ Good: Elvis operator
val length = name?.length ?: 0

// ✅ Good: let for non-null
name?.let {
    println("Name: $it")
}

// ❌ Bad: Force unwrap (avoid !!)
val length = name!!.length  // Can throw NPE!
```

---

### 3. Data Classes
```kotlin
// ✅ Good: Data class for data holders
data class User(
    val id: Int,
    val name: String,
    val email: String
)

// Auto-generates: equals(), hashCode(), toString(), copy()

// ❌ Bad: Regular class for simple data
class User(
    val id: Int,
    val name: String,
    val email: String
)
```

---

### 4. Extension Functions
```kotlin
// ✅ Good: Extend existing classes
fun String.isValidEmail(): Boolean {
    return contains("@") && contains(".")
}

fun List<Int>.average(): Double {
    return if (isEmpty()) 0.0 else sum().toDouble() / size
}

// Usage
val email = "user@example.com"
if (email.isValidEmail()) { }
```

---

### 5. Scope Functions
```kotlin
// ✅ Good: Use appropriate scope function

// let - null safety, transformation
user?.let {
    println(it.name)
}

// apply - initialization
val user = User().apply {
    name = "John"
    email = "john@example.com"
}

// also - side effects
val result = calculation().also {
    log("Result: $it")
}

// run - execute block
val result = run {
    val a = 10
    val b = 20
    a + b
}

// with - operate on object
with(user) {
    println(name)
    println(email)
}
```

---

### 6. Coroutines for Async
```kotlin
// ✅ Good: Coroutines
class MyViewModel : ViewModel() {
    fun loadData() {
        viewModelScope.launch {
            try {
                val data = repository.fetchData()
                _state.value = UiState.Success(data)
            } catch (e: Exception) {
                _state.value = UiState.Error(e.message)
            }
        }
    }
}

// ✅ Good: Structured concurrency
suspend fun loadUserAndPosts(userId: Int) = coroutineScope {
    val user = async { userRepository.getUser(userId) }
    val posts = async { postRepository.getPostsByUser(userId) }
    UserWithPosts(user.await(), posts.await())
}

// ❌ Bad: Blocking calls on main thread
fun loadData() {
    val data = repository.fetchData()  // Blocks UI!
}
```

---

### 7. Sealed Classes for State
```kotlin
// ✅ Good: Sealed class for restricted hierarchies
sealed class UiState<out T> {
    object Loading : UiState<Nothing>()
    data class Success<T>(val data: T) : UiState<T>()
    data class Error(val message: String?) : UiState<Nothing>()
}

// Usage with when (exhaustive)
when (state) {
    is UiState.Loading -> showLoading()
    is UiState.Success -> showData(state.data)
    is UiState.Error -> showError(state.message)
}
```

---

### 8. Type-Safe Builders (DSL)
```kotlin
// ✅ Good: DSL for structured configuration
@Composable
fun MyScreen() {
    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(16.dp)
    ) {
        Text("Title")
        Button(onClick = { }) {
            Text("Click me")
        }
    }
}
```

---

## 🚨 Common Issues

### Issue 1: Not Using Safe Calls
```kotlin
// ❌ Bad: Force unwrap
fun getUserName(user: User?): String {
    return user!!.name  // Can crash!
}

// ✅ Good: Safe call with Elvis
fun getUserName(user: User?): String {
    return user?.name ?: "Unknown"
}
```

---

### Issue 2: Mutable Collections When Immutable Would Work
```kotlin
// ❌ Bad: Mutable when not needed
val numbers = mutableListOf(1, 2, 3)
// Only reading, not modifying

// ✅ Good: Immutable
val numbers = listOf(1, 2, 3)
```

---

### Issue 3: Not Using Kotlin's Standard Library
```kotlin
// ❌ Bad: Manual iteration
val result = ArrayList<String>()
for (item in list) {
    if (item.length > 5) {
        result.add(item.uppercase())
    }
}

// ✅ Good: Functional style
val result = list
    .filter { it.length > 5 }
    .map { it.uppercase() }
```

---

### Issue 4: Ignoring `when` Exhaustiveness
```kotlin
// ❌ Bad: Non-exhaustive when
sealed class Result {
    object Loading : Result()
    data class Success(val data: String) : Result()
    data class Error(val message: String) : Result()
}

fun handle(result: Result) {
    when (result) {
        is Result.Success -> println(result.data)
        // Missing Loading and Error cases!
    }
}

// ✅ Good: Exhaustive when
fun handle(result: Result) = when (result) {
    Result.Loading -> showLoading()
    is Result.Success -> showData(result.data)
    is Result.Error -> showError(result.message)
}
```

---

### Issue 5: Not Leveraging Delegation
```kotlin
// ❌ Bad: Manual property implementation
class User {
    private var _name: String = ""
    var name: String
        get() = _name
        set(value) {
            _name = value
            notifyChange()
        }
}

// ✅ Good: Delegation
class User {
    var name: String by Delegates.observable("") { _, _, newValue ->
        notifyChange()
    }
}
```

---

## 🔍 Analysis Rules

### Code Quality Checks

**1. Function/Method Complexity**
```
- Max lines per function: 40 (warning at 30)
- Cyclomatic complexity: < 10
- Max parameters: 5 (consider parameter object)
- Max nesting level: 3
```

**2. Class Structure**
```
- Single Responsibility Principle
- Max methods per class: 15
- Prefer composition over inheritance
- Use interfaces for contracts
```

**3. Naming**
```
- camelCase: functions, properties
- PascalCase: classes, interfaces
- UPPER_SNAKE: constants
- No single-letter names (except lambda parameters)
```

**4. Null Safety**
```
- Avoid !! operator (force unwrap)
- Use ? for nullable types
- Prefer ?. and ?: operators
- Use let/run for null-safe blocks
```

**5. Immutability**
```
- Prefer val over var
- Use immutable collections (List, Set, Map)
- Data classes are immutable by default
```

---

### Android-Specific Checks

```
- Memory leaks: Check for Activity/Context references in ViewModel
- Lifecycle awareness: Use lifecycleScope, viewModelScope
- Compose: Proper state hoisting
- Compose: Avoid side effects in composition
- Resources: Use stringResource(), dimensionResource()
- Coroutines: Proper exception handling
```

---

### Spring Boot-Specific Checks

```
- Dependency injection: Constructor injection preferred
- Transaction management: @Transactional usage
- REST API: Proper HTTP methods and status codes
- Exception handling: @ExceptionHandler
- Configuration: Use @ConfigurationProperties
```

---

## 🛠️ Recommended Tools

### Linting
```bash
# Ktlint - Kotlin linter
./gradlew ktlintCheck
./gradlew ktlintFormat

# Detekt - Static analysis
./gradlew detekt
```

### Code Style
```kotlin
// .editorconfig
[*.{kt,kts}]
indent_size = 4
continuation_indent_size = 4
max_line_length = 120
```

### Build
```bash
# Gradle
./gradlew build
./gradlew test
./gradlew assemble

# Clean build
./gradlew clean build
```

---

## 📊 Example Analysis

### Input Code
```kotlin
fun processUsers(users: List<User>?) {
    if (users != null) {
        for (user in users) {
            if (user.age!! > 18) {
                println(user.name)
            }
        }
    }
}
```

### AGOY Analysis Output
```markdown
## Code Quality: 5/10

### 🔴 Critical Issues

**1. Force Unwrap (!!) on Nullable**
- Severity: Critical
- Line: 4
- Risk: NullPointerException
- Recommendation: Use safe call
```kotlin
if (user.age?.let { it > 18 } == true) {
```

### 🟡 Improvements Needed

**2. Null Check Can Be Simplified**
- Severity: Medium
- Line: 2
- Recommendation: Use safe call operator
```kotlin
users?.forEach { user ->
```

**3. Non-Functional Style**
- Severity: Low
- Lines: 2-7
- Recommendation: Use functional approach

### ✅ Refactored Code
```kotlin
fun processUsers(users: List<User>?) {
    users
        ?.filter { it.age?.let { age -> age > 18 } == true }
        ?.forEach { println(it.name) }
}

// Or more readable:
fun processAdultUsers(users: List<User>?) {
    users
        ?.filter { user -> user.age?.isAdult() == true }
        ?.forEach { user -> println(user.name) }
}

private fun Int.isAdult(): Boolean = this > 18
```

### 📊 Improvements
- ✅ Removed force unwrap (!!)
- ✅ Null-safe with ?.
- ✅ Functional style (filter + forEach)
- ✅ More readable
- ✅ Extension function for clarity

**New Quality Score: 9/10**
```

---

## 🔗 Resources

- **Official Docs:** https://kotlinlang.org/docs/
- **Style Guide:** https://kotlinlang.org/docs/coding-conventions.html
- **Coroutines:** https://kotlinlang.org/docs/coroutines-guide.html
- **Android + Kotlin:** https://developer.android.com/kotlin

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
