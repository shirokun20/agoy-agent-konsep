# 🚀 Go Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** Go 1.21+

---

## 🎯 Language Info

- **Name:** Go (Golang)
- **Version:** 1.21+ (1.22+ recommended)
- **Paradigm:** Procedural, Concurrent
- **Type System:** Static, strongly typed
- **Package Manager:** Go Modules (built-in)
- **Platforms:** Cross-platform (Linux, macOS, Windows)

---

## 🔍 Detection

### File Extensions
```
.go       - Go source file
```

### Module Files
```
go.mod    - Go module definition
go.sum    - Dependency checksums
```

### Project Patterns
```
cmd/
  app/
    main.go           ← Application entry point
    
internal/            ← Private application code
  handlers/
  services/
  models/
  
pkg/                 ← Public library code
  utils/
  
api/                 ← API definitions (OpenAPI, protobuf)

configs/             ← Configuration files
```

---

## 🎨 Frameworks

### Gin (Web Framework)

**Detection Markers:**
```go
// go.mod
require github.com/gin-gonic/gin v1.9.1

// Code markers:
import "github.com/gin-gonic/gin"

func main() {
    r := gin.Default()
    r.GET("/ping", func(c *gin.Context) {
        c.JSON(200, gin.H{"message": "pong"})
    })
    r.Run()
}
```

**Common Patterns:**
```go
// Router setup
func SetupRouter() *gin.Engine {
    r := gin.Default()
    
    // Middleware
    r.Use(AuthMiddleware())
    r.Use(LoggerMiddleware())
    
    // Route groups
    api := r.Group("/api/v1")
    {
        api.GET("/users", GetUsers)
        api.GET("/users/:id", GetUser)
        api.POST("/users", CreateUser)
        api.PUT("/users/:id", UpdateUser)
        api.DELETE("/users/:id", DeleteUser)
    }
    
    return r
}

// Handler
func GetUsers(c *gin.Context) {
    users, err := userService.GetAll()
    if err != nil {
        c.JSON(http.StatusInternalServerError, gin.H{
            "error": err.Error(),
        })
        return
    }
    
    c.JSON(http.StatusOK, users)
}

// Handler with validation
type CreateUserRequest struct {
    Name  string `json:"name" binding:"required,min=3"`
    Email string `json:"email" binding:"required,email"`
}

func CreateUser(c *gin.Context) {
    var req CreateUserRequest
    
    if err := c.ShouldBindJSON(&req); err != nil {
        c.JSON(http.StatusBadRequest, gin.H{
            "error": err.Error(),
        })
        return
    }
    
    user, err := userService.Create(req.Name, req.Email)
    if err != nil {
        c.JSON(http.StatusInternalServerError, gin.H{
            "error": err.Error(),
        })
        return
    }
    
    c.JSON(http.StatusCreated, user)
}
```

---

### Echo (Web Framework)

**Detection Markers:**
```go
// go.mod
require github.com/labstack/echo/v4 v4.11.0

// Code:
import "github.com/labstack/echo/v4"

e := echo.New()
e.GET("/", func(c echo.Context) error {
    return c.String(http.StatusOK, "Hello, World!")
})
```

---

### Fiber (Web Framework)

**Detection Markers:**
```go
// go.mod
require github.com/gofiber/fiber/v2 v2.50.0

// Code:
import "github.com/gofiber/fiber/v2"

app := fiber.New()
app.Get("/", func(c *fiber.Ctx) error {
    return c.SendString("Hello, World!")
})
```

---

### gRPC

**Detection Markers:**
```go
// go.mod
require google.golang.org/grpc v1.58.0

// Code:
import "google.golang.org/grpc"
```

---

## 📝 Naming Conventions

### Variables and Functions
```go
// camelCase for unexported
var userName string
var totalPrice int

func calculateTotal() int {
    return 100
}

// PascalCase for exported
var UserName string
var TotalPrice int

func CalculateTotal() int {
    return 100
}
```

### Types and Interfaces
```go
// PascalCase
type User struct {
    ID    int
    Name  string
    Email string
}

type UserRepository interface {
    FindByID(id int) (*User, error)
    Save(user *User) error
}
```

### Constants
```go
// PascalCase for exported
const MaxRetryCount = 3
const APIBaseURL = "https://api.example.com"

// camelCase for unexported
const defaultTimeout = 5 * time.Second
```

### Packages
```go
// lowercase, short, single word (no underscores)
package user
package httputil
package stringutil
```

### Files
```go
// lowercase with underscores
user_service.go
payment_handler.go
database_config.go

// Test files
user_service_test.go
```

---

## ✅ Best Practices

### 1. Error Handling
```go
// ✅ Good: Check every error
func GetUser(id int) (*User, error) {
    user, err := db.Query("SELECT * FROM users WHERE id = ?", id)
    if err != nil {
        return nil, fmt.Errorf("failed to query user: %w", err)
    }
    
    return user, nil
}

// ✅ Good: Wrap errors with context
func ProcessFile(path string) error {
    data, err := os.ReadFile(path)
    if err != nil {
        return fmt.Errorf("failed to read file %s: %w", path, err)
    }
    
    if err := processData(data); err != nil {
        return fmt.Errorf("failed to process data: %w", err)
    }
    
    return nil
}

// ❌ Bad: Ignoring errors
data, _ := os.ReadFile("file.txt")  // Don't ignore errors!
```

---

### 2. Defer for Cleanup
```go
// ✅ Good: Defer resource cleanup
func ReadFile(path string) ([]byte, error) {
    file, err := os.Open(path)
    if err != nil {
        return nil, err
    }
    defer file.Close()  // Always closes, even on error
    
    return io.ReadAll(file)
}

// ✅ Good: Multiple defers (LIFO order)
func Process() error {
    conn, err := openConnection()
    if err != nil {
        return err
    }
    defer conn.Close()
    
    tx, err := conn.Begin()
    if err != nil {
        return err
    }
    defer tx.Rollback()  // Rollback if commit not called
    
    // Do work...
    
    return tx.Commit()
}
```

---

### 3. Goroutines and Channels
```go
// ✅ Good: Goroutine with WaitGroup
func ProcessItems(items []string) {
    var wg sync.WaitGroup
    
    for _, item := range items {
        wg.Add(1)
        go func(item string) {
            defer wg.Done()
            process(item)
        }(item)  // Pass item to avoid closure issue
    }
    
    wg.Wait()
}

// ✅ Good: Channel for communication
func Generator(max int) <-chan int {
    ch := make(chan int)
    
    go func() {
        defer close(ch)
        for i := 0; i < max; i++ {
            ch <- i
        }
    }()
    
    return ch
}

// Usage
for num := range Generator(10) {
    fmt.Println(num)
}

// ❌ Bad: Goroutine leak (no wait)
for _, item := range items {
    go process(item)  // May not finish before main exits!
}
```

---

### 4. Context for Cancellation
```go
// ✅ Good: Context with timeout
func FetchUser(ctx context.Context, id int) (*User, error) {
    ctx, cancel := context.WithTimeout(ctx, 5*time.Second)
    defer cancel()
    
    req, err := http.NewRequestWithContext(ctx, "GET", 
        fmt.Sprintf("/users/%d", id), nil)
    if err != nil {
        return nil, err
    }
    
    resp, err := client.Do(req)
    if err != nil {
        return nil, err
    }
    defer resp.Body.Close()
    
    var user User
    if err := json.NewDecoder(resp.Body).Decode(&user); err != nil {
        return nil, err
    }
    
    return &user, nil
}

// ✅ Good: Respect context cancellation
func Worker(ctx context.Context) error {
    for {
        select {
        case <-ctx.Done():
            return ctx.Err()
        default:
            // Do work
            doWork()
        }
    }
}
```

---

### 5. Interfaces (Small & Focused)
```go
// ✅ Good: Small interface
type Reader interface {
    Read(p []byte) (n int, err error)
}

type Writer interface {
    Write(p []byte) (n int, err error)
}

// ✅ Good: Compose interfaces
type ReadWriter interface {
    Reader
    Writer
}

// ✅ Good: Accept interfaces, return structs
func ProcessData(r Reader) (*Result, error) {
    // Can work with any Reader
    data, err := io.ReadAll(r)
    if err != nil {
        return nil, err
    }
    
    return &Result{Data: data}, nil
}

// ❌ Bad: Fat interface
type UserService interface {
    Create(*User) error
    Update(*User) error
    Delete(int) error
    FindByID(int) (*User, error)
    FindByEmail(string) (*User, error)
    FindAll() ([]*User, error)
    // Too many methods!
}
```

---

### 6. Struct Embedding
```go
// ✅ Good: Embedding for composition
type BaseModel struct {
    ID        int
    CreatedAt time.Time
    UpdatedAt time.Time
}

type User struct {
    BaseModel          // Embedded
    Name      string
    Email     string
}

// Can access embedded fields directly
user := User{
    BaseModel: BaseModel{ID: 1},
    Name:      "John",
    Email:     "john@example.com",
}
fmt.Println(user.ID)  // Direct access to BaseModel.ID
```

---

### 7. Table-Driven Tests
```go
// ✅ Good: Table-driven tests
func TestAdd(t *testing.T) {
    tests := []struct {
        name     string
        a, b     int
        expected int
    }{
        {"positive numbers", 2, 3, 5},
        {"negative numbers", -2, -3, -5},
        {"mixed", -2, 3, 1},
        {"zeros", 0, 0, 0},
    }
    
    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            result := Add(tt.a, tt.b)
            if result != tt.expected {
                t.Errorf("Add(%d, %d) = %d; want %d", 
                    tt.a, tt.b, result, tt.expected)
            }
        })
    }
}
```

---

### 8. Use Make for Initialization
```go
// ✅ Good: Pre-allocate capacity if known
users := make([]User, 0, 100)  // Length 0, capacity 100

// ✅ Good: Initialize map
cache := make(map[string]*User)

// ✅ Good: Buffered channel
ch := make(chan int, 10)

// ⚠️ Nil slices are OK for empty
var users []User  // nil, but can be used
```

---

## 🚨 Common Issues

### Issue 1: Not Checking Errors
```go
// ❌ Bad: Ignoring error
data, _ := os.ReadFile("config.json")

// ✅ Good: Check error
data, err := os.ReadFile("config.json")
if err != nil {
    return fmt.Errorf("failed to read config: %w", err)
}
```

---

### Issue 2: Goroutine Closure Over Loop Variable
```go
// ❌ Bad: All goroutines see last value
for _, user := range users {
    go func() {
        process(user)  // All see last user!
    }()
}

// ✅ Good: Pass as parameter
for _, user := range users {
    go func(u User) {
        process(u)
    }(user)
}

// ✅ Good: Create local copy
for _, user := range users {
    user := user  // New variable
    go func() {
        process(user)
    }()
}
```

---

### Issue 3: Not Using sync.Mutex Properly
```go
// ❌ Bad: Race condition
type Counter struct {
    count int
}

func (c *Counter) Increment() {
    c.count++  // NOT thread-safe!
}

// ✅ Good: Mutex protection
type Counter struct {
    mu    sync.Mutex
    count int
}

func (c *Counter) Increment() {
    c.mu.Lock()
    defer c.mu.Unlock()
    c.count++
}

func (c *Counter) Value() int {
    c.mu.Lock()
    defer c.mu.Unlock()
    return c.count
}
```

---

### Issue 4: Pointer vs Value Receivers
```go
// ✅ Good: Pointer receiver for mutation
type User struct {
    Name string
}

func (u *User) SetName(name string) {
    u.Name = name  // Modifies original
}

// ✅ Good: Value receiver for no mutation
func (u User) GetName() string {
    return u.Name  // Read-only
}

// ⚠️ Be consistent: Use pointer receivers throughout if any method needs it
```

---

### Issue 5: Not Closing Channels
```go
// ❌ Bad: Never closes channel (goroutine leak)
func Generator() <-chan int {
    ch := make(chan int)
    go func() {
        for i := 0; i < 10; i++ {
            ch <- i
        }
        // Channel never closed!
    }()
    return ch
}

// ✅ Good: Close channel when done
func Generator() <-chan int {
    ch := make(chan int)
    go func() {
        defer close(ch)
        for i := 0; i < 10; i++ {
            ch <- i
        }
    }()
    return ch
}
```

---

## 🔍 Analysis Rules

### Code Quality Checks

**1. Function Complexity**
```
- Max lines per function: 50
- Cyclomatic complexity: < 10
- Max parameters: 4
- Max nesting level: 3
```

**2. Error Handling**
```
- Check all errors (no _ ignoring)
- Wrap errors with context (%w)
- Return errors, don't panic
- Log errors at boundaries
```

**3. Concurrency**
```
- Use WaitGroup or context for goroutine coordination
- Protect shared state with mutex
- Close channels when done
- Pass loop variables to goroutines
```

**4. Naming**
```
- Exported: PascalCase
- Unexported: camelCase
- Packages: lowercase, single word
- No underscores in names (except files/tests)
```

**5. Code Organization**
```
- Keep functions small
- Interfaces in consumer package
- Accept interfaces, return structs
- Use internal/ for private code
```

---

## 🛠️ Recommended Tools

### Go Tools
```bash
# Format code
go fmt ./...

# Lint
golangci-lint run

# Test
go test ./...
go test -v ./...          # Verbose
go test -cover ./...      # Coverage
go test -race ./...       # Race detection

# Build
go build
go build -o myapp cmd/app/main.go

# Mod management
go mod init
go mod tidy
go mod download
```

### Linting
```bash
# Install golangci-lint
go install github.com/golangci/golangci-lint/cmd/golangci-lint@latest

# Run
golangci-lint run
```

---

## 📊 Example Analysis

### Input Code
```go
func GetUsers() []User {
    rows, _ := db.Query("SELECT * FROM users")
    
    var users []User
    for rows.Next() {
        var user User
        rows.Scan(&user.ID, &user.Name)
        users = append(users, user)
    }
    
    return users
}
```

### AGOY Analysis Output
```markdown
## Code Quality: 3/10

### 🔴 Critical Issues

**1. Ignoring Error**
- Severity: Critical
- Line: 2
- Problem: Error from db.Query is ignored with `_`
- Impact: Silent failures, no error handling

**2. Not Checking rows.Scan Error**
- Severity: High
- Line: 6
- Problem: Scan can fail, error not checked

**3. Resource Leak**
- Severity: High
- Line: 2
- Problem: rows never closed
- Impact: Connection leak

### 🟡 Improvements Needed

**4. No Function Signature Error Return**
- Severity: Medium
- Line: 1
- Recommendation: Return error from function

### ✅ Refactored Code
```go
func GetUsers(ctx context.Context) ([]User, error) {
    rows, err := db.QueryContext(ctx, "SELECT id, name, email FROM users")
    if err != nil {
        return nil, fmt.Errorf("failed to query users: %w", err)
    }
    defer rows.Close()  // Always close
    
    var users []User
    
    for rows.Next() {
        var user User
        if err := rows.Scan(&user.ID, &user.Name, &user.Email); err != nil {
            return nil, fmt.Errorf("failed to scan user: %w", err)
        }
        users = append(users, user)
    }
    
    // Check for iteration errors
    if err := rows.Err(); err != nil {
        return nil, fmt.Errorf("error during iteration: %w", err)
    }
    
    return users, nil
}

// Usage:
users, err := GetUsers(ctx)
if err != nil {
    log.Printf("Failed to get users: %v", err)
    return err
}
```

### 📊 Improvements
- ✅ All errors checked and handled
- ✅ Proper resource cleanup (defer rows.Close)
- ✅ Context support for cancellation
- ✅ Error wrapping with %w
- ✅ Check rows.Err() after iteration
- ✅ Returns error from function

**New Quality Score: 10/10**
```

---

## 🔗 Resources

- **Official Docs:** https://go.dev/doc/
- **Effective Go:** https://go.dev/doc/effective_go
- **Go by Example:** https://gobyexample.com/
- **Gin Framework:** https://gin-gonic.com/

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
