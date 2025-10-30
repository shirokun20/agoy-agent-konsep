# 🦀 Rust Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** Rust 2021 Edition (1.70+)

---

## 🎯 Language Info

- **Name:** Rust
- **Version:** 1.70+ (2021 Edition recommended)
- **Paradigm:** Multi-paradigm (Systems, Functional, Concurrent)
- **Type System:** Static, strongly typed with type inference
- **Package Manager:** Cargo
- **Memory Safety:** Ownership, borrowing, and lifetimes

---

## 🔍 Detection

### File Extensions
```
.rs        - Rust source files
.toml      - Configuration files
```

### Build Files
```
Cargo.toml      - Project manifest and dependencies
Cargo.lock      - Dependency lock file
build.rs        - Build script
.cargo/config   - Cargo configuration
```

### Project Patterns
```
src/
  main.rs       ← Binary crate entry point
  lib.rs        ← Library crate entry point
  bin/          ← Additional binary targets
  
tests/          ← Integration tests
  common/       ← Shared test code
  
examples/       ← Example code
benches/        ← Benchmarks
```

---

## 🎨 Frameworks

### Web Frameworks

**Actix-web**
```rust
// Detection markers:
use actix_web::{web, App, HttpServer};

#[actix_web::main]
async fn main() {
    HttpServer::new(|| {
        App::new().service(...)
    })
}
```

**Rocket**
```rust
// Detection markers:
#[macro_use] extern crate rocket;
use rocket::{launch, get, routes};

#[launch]
fn rocket() -> _ {
    rocket::build().mount("/", routes![...])
}
```

**Axum**
```rust
// Detection markers:
use axum::{Router, routing::get};

async fn main() {
    let app = Router::new().route("/", get(handler));
}
```

### Async Runtime

**Tokio**
```rust
// Detection markers:
use tokio::main;

#[tokio::main]
async fn main() { }
```

### Serialization

**Serde**
```rust
// Detection markers:
use serde::{Serialize, Deserialize};

#[derive(Serialize, Deserialize)]
struct Config { }
```

---

## ✅ Good Code Examples

### 1. Proper Ownership and Borrowing

**Good:**
```rust
// ✅ Use references to avoid unnecessary moves
fn calculate_length(s: &String) -> usize {
    s.len()
}

fn main() {
    let s1 = String::from("hello");
    let len = calculate_length(&s1);
    println!("The length of '{}' is {}.", s1, len); // s1 still valid!
}
```

**Why it's good:**
- Uses borrowing (`&String`) instead of taking ownership
- Original value remains valid after function call
- No unnecessary allocations or clones

---

### 2. Error Handling with Result

**Good:**
```rust
// ✅ Use Result for operations that can fail
use std::fs::File;
use std::io::{self, Read};

fn read_username_from_file() -> Result<String, io::Error> {
    let mut username = String::new();
    File::open("username.txt")?.read_to_string(&mut username)?;
    Ok(username)
}

fn main() {
    match read_username_from_file() {
        Ok(username) => println!("User: {}", username),
        Err(e) => eprintln!("Error: {}", e),
    }
}
```

**Why it's good:**
- Uses `?` operator for error propagation
- Clear error handling with `Result`
- Caller decides how to handle errors

---

### 3. Iterator Patterns

**Good:**
```rust
// ✅ Use iterators for efficient collection processing
fn process_numbers(numbers: &[i32]) -> Vec<i32> {
    numbers
        .iter()
        .filter(|&&x| x > 0)
        .map(|&x| x * 2)
        .collect()
}
```

**Why it's good:**
- Zero-cost abstractions
- Lazy evaluation
- Composable and readable
- No unnecessary allocations

---

### 4. Trait Implementation

**Good:**
```rust
// ✅ Implement traits for polymorphism
trait Drawable {
    fn draw(&self);
}

struct Circle {
    radius: f64,
}

impl Drawable for Circle {
    fn draw(&self) {
        println!("Drawing circle with radius: {}", self.radius);
    }
}

fn render(shape: &dyn Drawable) {
    shape.draw();
}
```

**Why it's good:**
- Type-safe polymorphism
- Clear interfaces
- Zero runtime cost with static dispatch option

---

### 5. Lifetime Annotations

**Good:**
```rust
// ✅ Explicit lifetimes when needed
struct ImportantExcerpt<'a> {
    part: &'a str,
}

impl<'a> ImportantExcerpt<'a> {
    fn announce_and_return_part(&self, announcement: &str) -> &str {
        println!("Attention please: {}", announcement);
        self.part
    }
}
```

**Why it's good:**
- Compiler-enforced memory safety
- Clear lifetime relationships
- No dangling references possible

---

## ❌ Bad Code Examples

### 1. Excessive Cloning

**Bad:**
```rust
// ❌ Unnecessary clones everywhere
fn process_data(data: Vec<String>) -> Vec<String> {
    let clone1 = data.clone();
    let clone2 = clone1.clone();
    let clone3 = clone2.clone();
    clone3
}
```

**Why it's bad:**
- Unnecessary memory allocations
- Performance overhead
- Doesn't leverage Rust's ownership system

**Better:**
```rust
// ✅ Use references or move semantics
fn process_data(data: Vec<String>) -> Vec<String> {
    // If you need to consume the data, just move it
    data
}

// Or if you need to preserve it
fn process_data_ref(data: &[String]) -> Vec<String> {
    data.to_vec() // Clone only when necessary
}
```

---

### 2. Unwrap Abuse

**Bad:**
```rust
// ❌ Using unwrap() everywhere
fn read_config() -> Config {
    let file = File::open("config.toml").unwrap();
    let mut contents = String::new();
    file.read_to_string(&mut contents).unwrap();
    toml::from_str(&contents).unwrap()
}
```

**Why it's bad:**
- Will panic on any error
- No error context
- Not production-ready

**Better:**
```rust
// ✅ Proper error handling
use anyhow::{Result, Context};

fn read_config() -> Result<Config> {
    let mut contents = String::new();
    File::open("config.toml")
        .context("Failed to open config file")?
        .read_to_string(&mut contents)
        .context("Failed to read config file")?;
    
    toml::from_str(&contents)
        .context("Failed to parse config")
}
```

---

### 3. Mutable Everywhere

**Bad:**
```rust
// ❌ Everything is mutable
fn calculate_sum(mut numbers: Vec<i32>) -> i32 {
    let mut sum = 0;
    let mut i = 0;
    while i < numbers.len() {
        sum = sum + numbers[i];
        i = i + 1;
    }
    sum
}
```

**Why it's bad:**
- Unnecessary mutability
- Imperative style
- Not leveraging Rust's functional features

**Better:**
```rust
// ✅ Immutable and functional
fn calculate_sum(numbers: &[i32]) -> i32 {
    numbers.iter().sum()
}
```

---

### 4. Ignoring Compiler Warnings

**Bad:**
```rust
// ❌ Ignoring unused results
fn save_data(data: &str) {
    std::fs::write("data.txt", data); // Result ignored!
}
```

**Why it's bad:**
- Silent failures
- Lost error information
- Violates Rust's philosophy

**Better:**
```rust
// ✅ Handle Results properly
fn save_data(data: &str) -> std::io::Result<()> {
    std::fs::write("data.txt", data)?;
    Ok(())
}
```

---

### 5. Raw Pointers Without Reason

**Bad:**
```rust
// ❌ Using unsafe unnecessarily
fn get_value(data: &[i32], index: usize) -> i32 {
    unsafe {
        *data.as_ptr().add(index)
    }
}
```

**Why it's bad:**
- Bypasses Rust's safety guarantees
- No bounds checking
- Unsafe when safe alternative exists

**Better:**
```rust
// ✅ Use safe indexing
fn get_value(data: &[i32], index: usize) -> Option<i32> {
    data.get(index).copied()
}
```

---

## 📋 Best Practices

### Memory Management
- **Use ownership** to avoid garbage collection overhead
- **Borrow when possible** instead of cloning
- **Use `Cow<str>`** for potentially owned strings
- **Prefer `&str` over `String`** for function parameters
- **Use `Arc` for shared ownership** across threads

### Error Handling
- **Use `Result<T, E>`** for recoverable errors
- **Use `?` operator** for error propagation
- **Implement `Error` trait** for custom errors
- **Add context with `anyhow`** or `thiserror`
- **Never use `unwrap()` in production** code

### Async Programming
- **Use `async/await`** for concurrent operations
- **Choose runtime wisely** (Tokio, async-std)
- **Avoid blocking** in async contexts
- **Use `tokio::spawn`** for concurrent tasks
- **Handle cancellation** properly

### Testing
- **Write unit tests** with `#[cfg(test)]`
- **Use `assert!` macros** for assertions
- **Test error cases** explicitly
- **Use `cargo test`** for test execution
- **Write integration tests** in `tests/` directory

### Performance
- **Use `cargo bench`** for benchmarking
- **Profile with `perf`** or `flamegraph`
- **Avoid unnecessary allocations**
- **Use iterators** instead of loops
- **Consider `#[inline]`** for hot paths

### Documentation
- **Write doc comments** with `///`
- **Include examples** in documentation
- **Document panics** and errors
- **Use `cargo doc`** to generate docs
- **Add module-level documentation**

---

## 🔍 Analysis Rules

### Code Quality Checks

1. **Ownership Violations**
   - Check for: Unnecessary `.clone()` calls
   - Look for: Move semantics opportunities
   - Validate: Borrow checker satisfaction

2. **Error Handling**
   - Check for: `.unwrap()` and `.expect()` usage
   - Look for: Proper `Result` propagation
   - Validate: Error context preservation

3. **Safety**
   - Check for: Unnecessary `unsafe` blocks
   - Look for: Proper unsafe documentation
   - Validate: Soundness of unsafe code

4. **Performance**
   - Check for: Inefficient allocations
   - Look for: Iterator chain opportunities
   - Validate: Zero-cost abstractions usage

5. **Async Code**
   - Check for: Blocking calls in async contexts
   - Look for: Proper task spawning
   - Validate: Correct use of async runtime

---

## 📊 Example Analysis

### Before (Poor Code)
```rust
// Many issues here
fn process_users(users: Vec<User>) -> Vec<String> {
    let mut result = Vec::new();
    for user in users.clone() {
        let name = user.name.clone();
        if name.len() > 0 {
            result.push(name);
        }
    }
    result
}
```

**Issues:**
- Unnecessary `.clone()` on input vector
- Another `.clone()` on each name
- Imperative loop instead of iterator
- Manual length check instead of `is_empty()`

### After (Good Code)
```rust
// Clean, efficient, idiomatic Rust
fn process_users(users: &[User]) -> Vec<String> {
    users
        .iter()
        .map(|user| &user.name)
        .filter(|name| !name.is_empty())
        .cloned()
        .collect()
}
```

**Improvements:**
- Takes reference instead of ownership
- Uses iterator chain
- Only clones at the end
- More functional and readable

---

## 🚀 Quick Commands

```bash
# Create new project
cargo new my_project
cargo new --lib my_library

# Build project
cargo build
cargo build --release

# Run project
cargo run
cargo run --bin my_binary

# Test
cargo test
cargo test --all-features

# Check without building
cargo check

# Format code
cargo fmt

# Lint
cargo clippy

# Generate documentation
cargo doc --open

# Update dependencies
cargo update

# Add dependency
cargo add tokio serde
```

---

## 📚 Recommended Resources

- **The Rust Book**: https://doc.rust-lang.org/book/
- **Rust by Example**: https://doc.rust-lang.org/rust-by-example/
- **Rustlings**: Interactive exercises
- **Clippy**: Linting tool
- **Rust Analyzer**: IDE support

---

**Generated with AGOY Agent v2.3.0**
