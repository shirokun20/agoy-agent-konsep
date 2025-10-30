# ☕ Java Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** Java 17+ (21 LTS recommended)

---

## 🎯 Language Info

- **Name:** Java
- **Version:** Java 17+ (21 LTS recommended)
- **Paradigm:** Object-Oriented Programming (OOP)
- **Type System:** Static, strongly typed
- **Package Manager:** Maven, Gradle
- **Platforms:** JVM (Cross-platform)

---

## 🔍 Detection

### File Extensions
```
.java     - Java source file
```

### Build Files
```
pom.xml               - Maven
build.gradle          - Gradle (Groovy)
build.gradle.kts      - Gradle (Kotlin DSL)
settings.gradle       - Gradle settings
```

### Project Patterns
```
src/
  main/
    java/
      com/company/project/   ← Source code
    resources/               ← Config files
  test/
    java/                    ← Tests
    resources/               ← Test resources

target/                      ← Maven build output
build/                       ← Gradle build output
```

---

## 🎨 Frameworks

### Spring Boot

**Detection Markers:**
```xml
<!-- pom.xml -->
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-web</artifactId>
</dependency>
```

```java
// Code markers:
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class Application {
    public static void main(String[] args) {
        SpringApplication.run(Application.class, args);
    }
}
```

**Common Patterns:**
```java
// REST Controller
@RestController
@RequestMapping("/api/users")
public class UserController {
    
    private final UserService userService;
    
    // Constructor injection (preferred)
    public UserController(UserService userService) {
        this.userService = userService;
    }
    
    @GetMapping
    public List<User> getUsers() {
        return userService.findAll();
    }
    
    @GetMapping("/{id}")
    public ResponseEntity<User> getUserById(@PathVariable Long id) {
        return userService.findById(id)
            .map(ResponseEntity::ok)
            .orElse(ResponseEntity.notFound().build());
    }
    
    @PostMapping
    public ResponseEntity<User> createUser(@Valid @RequestBody UserDTO userDTO) {
        User user = userService.create(userDTO);
        return ResponseEntity.status(HttpStatus.CREATED).body(user);
    }
}

// Service Layer
@Service
public class UserService {
    
    private final UserRepository userRepository;
    
    public UserService(UserRepository userRepository) {
        this.userRepository = userRepository;
    }
    
    public List<User> findAll() {
        return userRepository.findAll();
    }
    
    public Optional<User> findById(Long id) {
        return userRepository.findById(id);
    }
    
    @Transactional
    public User create(UserDTO dto) {
        User user = new User();
        user.setName(dto.getName());
        user.setEmail(dto.getEmail());
        return userRepository.save(user);
    }
}

// Repository
@Repository
public interface UserRepository extends JpaRepository<User, Long> {
    Optional<User> findByEmail(String email);
    List<User> findByNameContaining(String name);
}
```

---

### Android

**Detection Markers:**
```gradle
// build.gradle
plugins {
    id 'com.android.application'
}

android {
    compileSdk 34
}

dependencies {
    implementation 'androidx.appcompat:appcompat:1.6.1'
    implementation 'com.google.android.material:material:1.11.0'
}
```

```java
// Code markers:
import android.os.Bundle;
import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
    }
}
```

**Common Patterns:**
```java
// Activity with ViewModel
public class UserActivity extends AppCompatActivity {
    
    private UserViewModel viewModel;
    private ActivityUserBinding binding;
    
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        binding = ActivityUserBinding.inflate(getLayoutInflater());
        setContentView(binding.getRoot());
        
        viewModel = new ViewModelProvider(this).get(UserViewModel.class);
        
        viewModel.getUsers().observe(this, users -> {
            // Update UI
            updateUserList(users);
        });
    }
}

// ViewModel
public class UserViewModel extends ViewModel {
    
    private final MutableLiveData<List<User>> users = new MutableLiveData<>();
    private final UserRepository repository;
    
    public UserViewModel(UserRepository repository) {
        this.repository = repository;
        loadUsers();
    }
    
    public LiveData<List<User>> getUsers() {
        return users;
    }
    
    private void loadUsers() {
        repository.getUsers(new Callback<List<User>>() {
            @Override
            public void onSuccess(List<User> result) {
                users.postValue(result);
            }
            
            @Override
            public void onError(Exception e) {
                // Handle error
            }
        });
    }
}
```

---

### JavaFX (Desktop)

**Detection Markers:**
```java
import javafx.application.Application;
import javafx.scene.Scene;
import javafx.stage.Stage;

public class MyApp extends Application {
    @Override
    public void start(Stage primaryStage) {
        // UI code
    }
}
```

---

## 📝 Naming Conventions

### Classes
```java
// PascalCase
public class UserAccount { }
public class PaymentProcessor { }
public interface UserRepository { }
public abstract class BaseEntity { }
```

### Methods and Variables
```java
// camelCase
private String userName;
private int totalPrice;

public void calculateTotal() { }
public User getUserById(int id) { }
```

### Constants
```java
// UPPER_SNAKE_CASE
public static final int MAX_RETRY_COUNT = 3;
public static final String API_BASE_URL = "https://api.example.com";
private static final long DEFAULT_TIMEOUT_MS = 5000L;
```

### Packages
```java
// lowercase, no underscores
package com.company.project.feature;
package com.company.project.data.repository;
```

### Interfaces
```java
// PascalCase (no "I" prefix in modern Java)

// ✅ Good
public interface UserRepository { }
public interface PaymentService { }

// ❌ Bad (old convention)
public interface IUserRepository { }
```

---

## ✅ Best Practices

### 1. SOLID Principles

**Single Responsibility**
```java
// ✅ Good: One responsibility
public class UserValidator {
    public boolean validate(User user) {
        return user != null 
            && user.getEmail() != null 
            && user.getEmail().contains("@");
    }
}

// ❌ Bad: Multiple responsibilities
public class User {
    private String email;
    
    public void saveToDatabase() { }  // Should be in repository
    public void sendEmail() { }       // Should be in service
    public boolean validate() { }     // Should be in validator
}
```

**Dependency Injection**
```java
// ✅ Good: Constructor injection
public class UserService {
    private final UserRepository repository;
    private final EmailService emailService;
    
    public UserService(UserRepository repository, EmailService emailService) {
        this.repository = repository;
        this.emailService = emailService;
    }
}

// ❌ Bad: Direct instantiation
public class UserService {
    private UserRepository repository = new UserRepository();
    private EmailService emailService = new EmailService();
}
```

---

### 2. Use Optional Instead of Null
```java
// ✅ Good: Return Optional
public Optional<User> findById(Long id) {
    return userRepository.findById(id);
}

// Usage
userService.findById(1L)
    .ifPresent(user -> System.out.println(user.getName()));

String name = userService.findById(1L)
    .map(User::getName)
    .orElse("Unknown");

// ❌ Bad: Return null
public User findById(Long id) {
    return userRepository.findById(id);  // May return null!
}
```

---

### 3. Immutability
```java
// ✅ Good: Immutable class
public final class User {
    private final Long id;
    private final String name;
    private final String email;
    
    public User(Long id, String name, String email) {
        this.id = id;
        this.name = name;
        this.email = email;
    }
    
    // Only getters, no setters
    public Long getId() { return id; }
    public String getName() { return name; }
    public String getEmail() { return email; }
    
    // Create new instance for changes
    public User withName(String newName) {
        return new User(this.id, newName, this.email);
    }
}

// ✅ Good: Java 16+ Record (immutable by default)
public record User(Long id, String name, String email) {
    // Immutable, with auto-generated getters, equals, hashCode, toString
}
```

---

### 4. Streams API
```java
// ✅ Good: Functional style with streams
List<String> names = users.stream()
    .filter(user -> user.getAge() > 18)
    .map(User::getName)
    .sorted()
    .collect(Collectors.toList());

// ✅ Good: Reduce
int totalAge = users.stream()
    .mapToInt(User::getAge)
    .sum();

// ✅ Good: Group by
Map<String, List<User>> byCity = users.stream()
    .collect(Collectors.groupingBy(User::getCity));

// ❌ Bad: Imperative style when stream would work
List<String> names = new ArrayList<>();
for (User user : users) {
    if (user.getAge() > 18) {
        names.add(user.getName());
    }
}
Collections.sort(names);
```

---

### 5. Try-with-Resources
```java
// ✅ Good: Auto-close resources
public String readFile(String path) throws IOException {
    try (BufferedReader reader = new BufferedReader(new FileReader(path))) {
        return reader.lines()
            .collect(Collectors.joining("\n"));
    }
}

// ❌ Bad: Manual close (error-prone)
public String readFile(String path) throws IOException {
    BufferedReader reader = new BufferedReader(new FileReader(path));
    try {
        return reader.lines().collect(Collectors.joining("\n"));
    } finally {
        reader.close();  // Easy to forget!
    }
}
```

---

### 6. Exception Handling
```java
// ✅ Good: Specific exceptions
public User findByEmail(String email) throws UserNotFoundException {
    return userRepository.findByEmail(email)
        .orElseThrow(() -> new UserNotFoundException("User not found: " + email));
}

// ✅ Good: Custom exceptions
public class UserNotFoundException extends RuntimeException {
    public UserNotFoundException(String message) {
        super(message);
    }
}

// ❌ Bad: Catching generic Exception
try {
    // code
} catch (Exception e) {
    // Too broad!
}

// ❌ Bad: Empty catch
try {
    // code
} catch (IOException e) {
    // Silent failure!
}
```

---

### 7. Builder Pattern
```java
// ✅ Good: Builder for complex objects
public class User {
    private final Long id;
    private final String name;
    private final String email;
    private final String phone;
    private final String address;
    
    private User(Builder builder) {
        this.id = builder.id;
        this.name = builder.name;
        this.email = builder.email;
        this.phone = builder.phone;
        this.address = builder.address;
    }
    
    public static class Builder {
        private Long id;
        private String name;
        private String email;
        private String phone;
        private String address;
        
        public Builder id(Long id) {
            this.id = id;
            return this;
        }
        
        public Builder name(String name) {
            this.name = name;
            return this;
        }
        
        public Builder email(String email) {
            this.email = email;
            return this;
        }
        
        public User build() {
            return new User(this);
        }
    }
}

// Usage
User user = new User.Builder()
    .id(1L)
    .name("John")
    .email("john@example.com")
    .build();

// Or use Lombok
@Builder
public class User {
    private Long id;
    private String name;
    private String email;
}
```

---

## 🚨 Common Issues

### Issue 1: Not Using StringBuilder for Concatenation
```java
// ❌ Bad: String concatenation in loop
String result = "";
for (int i = 0; i < 1000; i++) {
    result += i;  // Creates new String object each time!
}

// ✅ Good: StringBuilder
StringBuilder sb = new StringBuilder();
for (int i = 0; i < 1000; i++) {
    sb.append(i);
}
String result = sb.toString();
```

---

### Issue 2: Comparing Objects with ==
```java
// ❌ Bad: Reference comparison
String str1 = new String("hello");
String str2 = new String("hello");
if (str1 == str2) {  // false! Different objects
    // Won't execute
}

// ✅ Good: Value comparison
if (str1.equals(str2)) {  // true! Same value
    // Will execute
}

// ✅ Good: Null-safe comparison (Java 7+)
if (Objects.equals(str1, str2)) {
    // Safe even if str1 or str2 is null
}
```

---

### Issue 3: Memory Leaks with Collections
```java
// ❌ Bad: Static collection grows forever
public class UserCache {
    private static final Map<Long, User> cache = new HashMap<>();
    
    public static void addUser(User user) {
        cache.put(user.getId(), user);  // Never removed!
    }
}

// ✅ Good: Use WeakHashMap or clear when needed
public class UserCache {
    private static final Map<Long, User> cache = new WeakHashMap<>();
    
    public static void addUser(User user) {
        cache.put(user.getId(), user);  // Can be GC'd
    }
}
```

---

### Issue 4: Not Closing Resources
```java
// ❌ Bad: Resource leak
public void readFile(String path) throws IOException {
    FileInputStream fis = new FileInputStream(path);
    // Use fis...
    // Forgot to close!
}

// ✅ Good: Try-with-resources
public void readFile(String path) throws IOException {
    try (FileInputStream fis = new FileInputStream(path)) {
        // Use fis...
    }  // Auto-closed
}
```

---

### Issue 5: Ignoring Exceptions
```java
// ❌ Bad: Silent failure
try {
    saveUser(user);
} catch (Exception e) {
    // Ignored!
}

// ✅ Good: Log and handle
try {
    saveUser(user);
} catch (DataAccessException e) {
    logger.error("Failed to save user: {}", user.getId(), e);
    throw new ServiceException("Failed to save user", e);
}
```

---

## 🔍 Analysis Rules

### Code Quality Checks

**1. Method Complexity**
```
- Max lines per method: 40
- Cyclomatic complexity: < 10
- Max parameters: 4 (use object parameter)
- Max nesting level: 3
```

**2. Class Structure**
```
- Single Responsibility Principle
- Max methods per class: 15
- Constructor injection preferred
- Avoid utility classes with only static methods
```

**3. Naming**
```
- PascalCase: Classes, interfaces
- camelCase: Methods, variables
- UPPER_SNAKE: Constants
- No single-letter names (except loop counters)
```

**4. Exception Handling**
```
- Catch specific exceptions
- Always log exceptions
- Don't swallow exceptions
- Use try-with-resources
```

**5. Java Version Features**
```
- Use Optional instead of null
- Use Streams API
- Use Records (Java 16+)
- Use var for local variables (Java 10+)
```

---

## 🛠️ Recommended Tools

### Build Tools
```bash
# Maven
mvn clean install
mvn test
mvn spring-boot:run

# Gradle
./gradlew build
./gradlew test
./gradlew bootRun
```

### Code Quality
```bash
# Checkstyle - Code style
mvn checkstyle:check

# PMD - Code analysis
mvn pmd:check

# SpotBugs - Bug detection
mvn spotbugs:check

# SonarQube - Complete analysis
mvn sonar:sonar
```

### Testing
```bash
# JUnit 5
mvn test

# Coverage with JaCoCo
mvn jacoco:report
```

---

## 📊 Example Analysis

### Input Code
```java
public class UserService {
    private static UserRepository repository = new UserRepository();
    
    public User getUser(int id) {
        User user = repository.findById(id);
        if (user == null) {
            return null;
        }
        return user;
    }
}
```

### AGOY Analysis Output
```markdown
## Code Quality: 4/10

### 🔴 Critical Issues

**1. Static Field with Direct Instantiation**
- Severity: Critical
- Line: 2
- Problem: Tight coupling, can't be mocked for testing
- Recommendation: Use dependency injection

**2. Returning Null**
- Severity: High
- Line: 6
- Problem: Caller must remember null check
- Recommendation: Return Optional<User>

### 🟡 Improvements Needed

**3. Primitive Type for ID**
- Severity: Low
- Line: 4
- Recommendation: Use Long for database IDs

### ✅ Refactored Code
```java
public class UserService {
    
    private final UserRepository repository;
    
    // Constructor injection
    public UserService(UserRepository repository) {
        this.repository = repository;
    }
    
    public Optional<User> getUser(Long id) {
        return repository.findById(id);
    }
}

// Usage
Optional<User> user = userService.getUser(1L);

// Pattern 1: ifPresent
user.ifPresent(u -> System.out.println(u.getName()));

// Pattern 2: orElse
String name = user.map(User::getName).orElse("Unknown");

// Pattern 3: orElseThrow
User u = user.orElseThrow(() -> 
    new UserNotFoundException("User not found"));
```

### 📊 Improvements
- ✅ Dependency injection (testable)
- ✅ Final field (immutable)
- ✅ Optional return (no null)
- ✅ Long ID (standard)
- ✅ Constructor injection

**New Quality Score: 10/10**
```

---

## 🔗 Resources

- **Official Docs:** https://docs.oracle.com/en/java/
- **Spring Boot:** https://spring.io/projects/spring-boot
- **Effective Java:** (Book by Joshua Bloch)
- **Java Design Patterns:** https://java-design-patterns.com/

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
