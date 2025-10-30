# 🎯 C++ Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** C++17/C++20

---

## 🎯 Language Info

- **Name:** C++
- **Version:** C++17/20 (Modern C++)
- **Paradigm:** Multi-paradigm (OOP, Generic, Procedural)
- **Type System:** Static with strong typing
- **Build System:** CMake, Make, Ninja
- **Package Manager:** Conan, vcpkg

---

## 🔍 Detection

### File Extensions
```
.cpp, .cc, .cxx  - C++ source files
.h, .hpp, .hxx   - Header files
.inl             - Inline files
```

### Build Files
```
CMakeLists.txt   - CMake build file
Makefile         - Make build file
conanfile.txt    - Conan dependencies
vcpkg.json       - vcpkg dependencies
meson.build      - Meson build file
```

### Project Patterns
```
include/
  project/       ← Public headers
    
src/             ← Implementation files
  main.cpp       ← Entry point
  
tests/           ← Test files
  
build/           ← Build output
  
CMakeLists.txt   ← Build configuration
```

---

## 🎨 Frameworks & Libraries

### Standard Library (STL)

**Detection:**
```cpp
#include <iostream>
#include <vector>
#include <string>
#include <memory>
#include <algorithm>

using namespace std;  // Avoid in headers!
```

### Boost

```cpp
#include <boost/asio.hpp>
#include <boost/filesystem.hpp>
#include <boost/algorithm/string.hpp>
```

### Qt Framework

```cpp
#include <QApplication>
#include <QWidget>
#include <QString>

class MainWindow : public QWidget {
    Q_OBJECT
};
```

### CMake Detection

```cmake
cmake_minimum_required(VERSION 3.15)
project(MyProject VERSION 1.0.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
```

---

## ✅ Good Code Examples

### 1. RAII and Smart Pointers

**Good:**
```cpp
// ✅ RAII with smart pointers
#include <memory>
#include <vector>
#include <fstream>

// ✅ Use unique_ptr for exclusive ownership
class ResourceManager {
public:
    std::unique_ptr<Resource> createResource(const std::string& name) {
        return std::make_unique<Resource>(name);
    }
    
    void processResource(std::unique_ptr<Resource> resource) {
        // Takes ownership, automatically cleaned up
        resource->process();
    }  // resource automatically deleted here
};

// ✅ Use shared_ptr for shared ownership
class DataCache {
private:
    std::vector<std::shared_ptr<Data>> cache_;
    
public:
    std::shared_ptr<Data> getData(const std::string& key) {
        // Returns shared ownership
        for (const auto& data : cache_) {
            if (data->key() == key) {
                return data;  // Reference count increases
            }
        }
        return nullptr;
    }
    
    void addData(std::shared_ptr<Data> data) {
        cache_.push_back(data);  // Shared ownership
    }
};

// ✅ RAII for file handling
class FileHandler {
private:
    std::unique_ptr<std::ifstream> file_;
    
public:
    explicit FileHandler(const std::string& filename) 
        : file_(std::make_unique<std::ifstream>(filename)) {
        if (!file_->is_open()) {
            throw std::runtime_error("Failed to open file: " + filename);
        }
    }
    
    // No need for explicit destructor, unique_ptr handles it
    
    std::string readLine() {
        std::string line;
        if (file_ && std::getline(*file_, line)) {
            return line;
        }
        return "";
    }
};

// ✅ Custom deleter with unique_ptr
void closeSocket(int* sockfd) {
    if (sockfd && *sockfd >= 0) {
        ::close(*sockfd);
    }
    delete sockfd;
}

class NetworkConnection {
private:
    std::unique_ptr<int, decltype(&closeSocket)> socket_;
    
public:
    NetworkConnection(const std::string& host, int port)
        : socket_(new int(connectToHost(host, port)), closeSocket) {
    }
    
    // Socket automatically closed when object destroyed
};
```

**Why it's good:**
- RAII ensures proper cleanup
- No manual memory management
- Exception-safe
- Clear ownership semantics
- Automatic resource management

---

### 2. Move Semantics and Perfect Forwarding

**Good:**
```cpp
// ✅ Move semantics for efficiency
#include <utility>
#include <string>
#include <vector>

class Buffer {
private:
    std::vector<char> data_;
    
public:
    // Constructor
    explicit Buffer(size_t size) : data_(size) {}
    
    // Copy constructor
    Buffer(const Buffer& other) : data_(other.data_) {
        std::cout << "Copy constructor called\n";
    }
    
    // Move constructor
    Buffer(Buffer&& other) noexcept : data_(std::move(other.data_)) {
        std::cout << "Move constructor called\n";
    }
    
    // Copy assignment
    Buffer& operator=(const Buffer& other) {
        if (this != &other) {
            data_ = other.data_;
        }
        return *this;
    }
    
    // Move assignment
    Buffer& operator=(Buffer&& other) noexcept {
        if (this != &other) {
            data_ = std::move(other.data_);
        }
        return *this;
    }
    
    size_t size() const { return data_.size(); }
};

// ✅ Perfect forwarding
template<typename T, typename... Args>
std::unique_ptr<T> make_object(Args&&... args) {
    return std::make_unique<T>(std::forward<Args>(args)...);
}

// ✅ Using move semantics
class ResourceManager {
private:
    std::vector<Buffer> buffers_;
    
public:
    void addBuffer(Buffer buffer) {
        // Move buffer into vector
        buffers_.push_back(std::move(buffer));
    }
    
    Buffer getBuffer(size_t index) {
        // Return by value, uses move
        if (index < buffers_.size()) {
            Buffer result = std::move(buffers_[index]);
            buffers_.erase(buffers_.begin() + index);
            return result;  // NRVO or move
        }
        throw std::out_of_range("Invalid index");
    }
};

// ✅ Factory with perfect forwarding
class Widget {
private:
    std::string name_;
    int value_;
    
public:
    Widget(std::string name, int value) 
        : name_(std::move(name)), value_(value) {}
};

template<typename... Args>
std::unique_ptr<Widget> createWidget(Args&&... args) {
    return std::make_unique<Widget>(std::forward<Args>(args)...);
}

// Usage
auto widget1 = createWidget("test", 42);  // Perfect forwarding
auto widget2 = createWidget(std::string("moved"), 100);
```

**Why it's good:**
- Efficient resource transfer
- Avoids unnecessary copies
- Perfect forwarding preserves value categories
- Rule of five properly implemented
- Modern C++ idioms

---

### 3. Modern C++ Features

**Good:**
```cpp
// ✅ C++17/20 features
#include <optional>
#include <variant>
#include <string_view>
#include <filesystem>
#include <span>

namespace fs = std::filesystem;

// ✅ std::optional for nullable values
class UserDatabase {
public:
    std::optional<User> findUser(const std::string& id) {
        auto it = users_.find(id);
        if (it != users_.end()) {
            return it->second;
        }
        return std::nullopt;  // No value
    }
    
    void processUser(const std::string& id) {
        if (auto user = findUser(id)) {
            // User found
            std::cout << "Found: " << user->name << '\n';
        } else {
            std::cout << "User not found\n";
        }
    }
    
private:
    std::unordered_map<std::string, User> users_;
};

// ✅ std::variant for type-safe unions
using Value = std::variant<int, double, std::string>;

class ConfigParser {
public:
    Value parseValue(const std::string& input) {
        if (isInteger(input)) {
            return std::stoi(input);
        } else if (isDouble(input)) {
            return std::stod(input);
        }
        return input;
    }
    
    void printValue(const Value& val) {
        std::visit([](const auto& v) {
            std::cout << v << '\n';
        }, val);
    }
};

// ✅ std::string_view for non-owning strings
void processString(std::string_view str) {
    // No copy, just view
    if (str.starts_with("prefix")) {
        std::cout << "Has prefix\n";
    }
    
    // Can create substring views without allocation
    auto substr = str.substr(0, 5);
}

// ✅ Structured bindings
std::pair<bool, std::string> validate(const std::string& input) {
    if (input.empty()) {
        return {false, "Input is empty"};
    }
    return {true, ""};
}

// Usage
auto [success, error] = validate(input);
if (!success) {
    std::cerr << "Error: " << error << '\n';
}

// ✅ if-init statement (C++17)
if (auto result = computeValue(); result > 0) {
    // Use result in this scope
    process(result);
}

// ✅ Filesystem operations
void processFiles(const fs::path& directory) {
    if (!fs::exists(directory)) {
        fs::create_directories(directory);
    }
    
    for (const auto& entry : fs::directory_iterator(directory)) {
        if (entry.is_regular_file() && entry.path().extension() == ".txt") {
            std::cout << "Processing: " << entry.path() << '\n';
        }
    }
}
```

**Why it's good:**
- Modern C++ features
- Type safety with variant
- Efficient with string_view
- std::optional for nullable types
- Filesystem library for portability

---

### 4. Const Correctness and References

**Good:**
```cpp
// ✅ Const correctness
class Point {
private:
    double x_, y_;
    
public:
    Point(double x, double y) : x_(x), y_(y) {}
    
    // Const member functions
    double x() const { return x_; }
    double y() const { return y_; }
    
    double distance(const Point& other) const {
        double dx = x_ - other.x_;
        double dy = y_ - other.y_;
        return std::sqrt(dx * dx + dy * dy);
    }
    
    // Non-const for modification
    void setX(double x) { x_ = x; }
    void setY(double y) { y_ = y; }
};

// ✅ Pass by const reference for large objects
void processUsers(const std::vector<User>& users) {
    // No copy, read-only access
    for (const auto& user : users) {
        std::cout << user.name() << '\n';
    }
}

// ✅ Return by const reference when safe
class DataStore {
private:
    std::vector<std::string> data_;
    
public:
    const std::string& at(size_t index) const {
        return data_.at(index);  // Safe, data_ outlives return
    }
    
    // Return by value for temporaries
    std::string get(size_t index) const {
        if (index < data_.size()) {
            return data_[index];
        }
        return "";
    }
};

// ✅ Const pointers
void processData(const Data* data) {
    // Cannot modify *data
    std::cout << data->value() << '\n';
}

// ✅ Mutable for logical constness
class Cache {
private:
    mutable std::unordered_map<std::string, int> cache_;
    
public:
    int compute(const std::string& key) const {
        auto it = cache_.find(key);
        if (it != cache_.end()) {
            return it->second;
        }
        
        // Can modify cache_ even in const function
        int result = expensiveComputation(key);
        cache_[key] = result;
        return result;
    }
};
```

**Why it's good:**
- Clear const correctness
- Compiler-enforced immutability
- Pass by const reference for efficiency
- Proper use of mutable
- Const member functions

---

### 5. Template Programming and Concepts (C++20)

**Good:**
```cpp
// ✅ Concepts for template constraints (C++20)
#include <concepts>
#include <type_traits>

// Define concepts
template<typename T>
concept Numeric = std::is_arithmetic_v<T>;

template<typename T>
concept Printable = requires(T t) {
    { std::cout << t } -> std::convertible_to<std::ostream&>;
};

// ✅ Use concepts in templates
template<Numeric T>
T add(T a, T b) {
    return a + b;
}

template<Printable T>
void print(const T& value) {
    std::cout << value << '\n';
}

// ✅ SFINAE alternative with concepts
template<typename T>
requires std::is_integral_v<T>
T square(T value) {
    return value * value;
}

// ✅ Template specialization
template<typename T>
class Container {
public:
    void process(const T& value) {
        std::cout << "Generic: " << value << '\n';
    }
};

// Specialization for strings
template<>
class Container<std::string> {
public:
    void process(const std::string& value) {
        std::cout << "String: " << value.size() << " chars\n";
    }
};

// ✅ Variadic templates
template<typename... Args>
void print_all(Args&&... args) {
    (std::cout << ... << args) << '\n';  // Fold expression
}

// ✅ Type traits
template<typename T>
class SmartContainer {
private:
    using StorageType = std::conditional_t<
        std::is_trivially_copyable_v<T>,
        std::vector<T>,
        std::vector<std::unique_ptr<T>>
    >;
    
    StorageType data_;
    
public:
    // Implementation adapts based on T
};
```

**Why it's good:**
- Concepts make templates clearer
- Better error messages
- Type safety at compile time
- Flexible generic programming
- Modern C++20 features

---

## ❌ Bad Code Examples

### 1. Raw Pointers and Manual Memory Management

**Bad:**
```cpp
// ❌ Raw pointers with manual delete
class DataManager {
private:
    Data* data_;  // Raw pointer!
    
public:
    DataManager() {
        data_ = new Data();  // Manual allocation
    }
    
    ~DataManager() {
        delete data_;  // Manual deletion (easy to forget!)
    }
    
    // Missing copy constructor and copy assignment!
    // Double delete if copied!
};

// ❌ Naked new/delete
void processData() {
    int* numbers = new int[100];  // Manual allocation
    
    // ... lots of code ...
    
    if (someCondition) {
        return;  // Memory leak!
    }
    
    delete[] numbers;  // Easy to forget or not reach
}

// ❌ Returning raw pointers
Data* createData() {
    return new Data();  // Who owns this? Who deletes it?
}
```

**Why it's bad:**
- Memory leaks
- Double delete bugs
- Dangling pointers
- No exception safety
- Manual resource management

**Better:**
```cpp
// ✅ Smart pointers and RAII
class DataManager {
private:
    std::unique_ptr<Data> data_;
    
public:
    DataManager() : data_(std::make_unique<Data>()) {}
    
    // Compiler-generated destructor is perfect
    // Move semantics work automatically
};

// ✅ Vector instead of raw arrays
void processData() {
    std::vector<int> numbers(100);
    
    if (someCondition) {
        return;  // No leak, vector cleans up
    }
    
    // Automatic cleanup
}

// ✅ Return smart pointers
std::unique_ptr<Data> createData() {
    return std::make_unique<Data>();
}
```

---

### 2. Ignoring Const Correctness

**Bad:**
```cpp
// ❌ No const correctness
class Point {
private:
    double x, y;
    
public:
    // Should be const!
    double getX() { return x; }
    double getY() { return y; }
    
    // Should take const reference!
    double distance(Point& other) {
        return sqrt((x - other.x) * (x - other.x) + 
                   (y - other.y) * (y - other.y));
    }
};

// ❌ Passing large objects by value
void processUsers(std::vector<User> users) {  // Expensive copy!
    for (User u : users) {  // Another copy!
        std::cout << u.name << '\n';
    }
}
```

**Why it's bad:**
- Can't use with const objects
- Unnecessary copies
- Poor performance
- No compile-time guarantees

**Better:**
```cpp
// ✅ Proper const correctness
class Point {
private:
    double x_, y_;
    
public:
    double x() const { return x_; }
    double y() const { return y_; }
    
    double distance(const Point& other) const {
        double dx = x_ - other.x_;
        double dy = y_ - other.y_;
        return std::sqrt(dx * dx + dy * dy);
    }
};

// ✅ Pass by const reference
void processUsers(const std::vector<User>& users) {
    for (const auto& user : users) {
        std::cout << user.name() << '\n';
    }
}
```

---

### 3. Using namespace std in Headers

**Bad:**
```cpp
// ❌ header.h
#ifndef HEADER_H
#define HEADER_H

using namespace std;  // Pollutes global namespace!

class MyClass {
public:
    vector<string> getData();  // Ambiguous if user has own vector
};

#endif
```

**Why it's bad:**
- Pollutes namespace
- Name conflicts
- Affects all includers
- Bad practice

**Better:**
```cpp
// ✅ header.h
#ifndef HEADER_H
#define HEADER_H

#include <vector>
#include <string>

class MyClass {
public:
    std::vector<std::string> getData();
};

#endif
```

---

### 4. Not Following Rule of Five

**Bad:**
```cpp
// ❌ Incomplete special member functions
class Resource {
private:
    int* data_;
    size_t size_;
    
public:
    Resource(size_t size) : size_(size) {
        data_ = new int[size];
    }
    
    ~Resource() {
        delete[] data_;
    }
    
    // Missing copy constructor!
    // Missing copy assignment!
    // Missing move constructor!
    // Missing move assignment!
};

// Leads to double delete:
Resource r1(10);
Resource r2 = r1;  // Shallow copy!
// Both destructors delete same memory!
```

**Why it's bad:**
- Double delete
- Shallow copies
- Resource leaks
- Undefined behavior

**Better:**
```cpp
// ✅ Rule of five or use smart pointers
class Resource {
private:
    std::unique_ptr<int[]> data_;
    size_t size_;
    
public:
    explicit Resource(size_t size) 
        : data_(std::make_unique<int[]>(size)), size_(size) {}
    
    // Compiler-generated move operations work perfectly!
    // Copy operations deleted by default (good!)
};

// Or implement all five:
class Resource {
private:
    int* data_;
    size_t size_;
    
public:
    explicit Resource(size_t size);
    ~Resource();
    
    Resource(const Resource& other);             // Copy ctor
    Resource& operator=(const Resource& other);  // Copy assign
    Resource(Resource&& other) noexcept;         // Move ctor
    Resource& operator=(Resource&& other) noexcept;  // Move assign
};
```

---

### 5. Not Using Standard Algorithms

**Bad:**
```cpp
// ❌ Manual loops for standard operations
std::vector<int> numbers = {1, 2, 3, 4, 5};

// Finding an element
int target = 3;
bool found = false;
for (size_t i = 0; i < numbers.size(); ++i) {
    if (numbers[i] == target) {
        found = true;
        break;
    }
}

// Sorting
for (size_t i = 0; i < numbers.size(); ++i) {
    for (size_t j = i + 1; j < numbers.size(); ++j) {
        if (numbers[i] > numbers[j]) {
            int temp = numbers[i];
            numbers[i] = numbers[j];
            numbers[j] = temp;
        }
    }
}
```

**Why it's bad:**
- Verbose and error-prone
- Inefficient algorithms
- Not idiomatic C++
- Harder to read

**Better:**
```cpp
// ✅ Use standard algorithms
#include <algorithm>

std::vector<int> numbers = {1, 2, 3, 4, 5};

// Finding
auto it = std::find(numbers.begin(), numbers.end(), 3);
bool found = (it != numbers.end());

// Sorting
std::sort(numbers.begin(), numbers.end());

// Or with ranges (C++20)
auto it = std::ranges::find(numbers, 3);
std::ranges::sort(numbers);
```

---

## 📋 Best Practices

### Memory Management
- **Use RAII** for all resources
- **Smart pointers** instead of raw pointers
- **std::make_unique/make_shared** for allocation
- **Move semantics** for efficiency
- **Rule of zero or rule of five**

### Modern C++
- **auto for type deduction** when clear
- **Range-based for loops**
- **std::optional for nullable** values
- **std::variant for type-safe** unions
- **Concepts (C++20)** for templates

### Performance
- **Pass by const reference** for large objects
- **Move semantics** for transfers
- **Reserve vector capacity** when known
- **Use string_view** for non-owning strings
- **Inline small functions**

### Safety
- **Const correctness** everywhere
- **Avoid raw pointers**
- **Prefer references** to pointers
- **No naked new/delete**
- **Exception-safe code**

### Code Organization
- **Header guards** or #pragma once
- **Forward declarations** to reduce dependencies
- **No using namespace** in headers
- **Include what you use**
- **Separate interface/implementation**

---

## 🔍 Analysis Rules

### Code Quality Checks

1. **Memory Safety**
   - Check for: Raw pointers, naked new/delete
   - Look for: Smart pointers, RAII
   - Validate: No memory leaks

2. **Modern C++**
   - Check for: C-style casts, manual loops
   - Look for: auto, algorithms, ranges
   - Validate: C++17/20 features

3. **Const Correctness**
   - Check for: Missing const qualifiers
   - Look for: Const member functions
   - Validate: Pass by const reference

4. **Resource Management**
   - Check for: Rule of three/five violations
   - Look for: RAII patterns
   - Validate: Exception safety

5. **Performance**
   - Check for: Unnecessary copies
   - Look for: Move semantics
   - Validate: Efficient algorithms

---

## 📊 Example Analysis

### Before (Poor Code)
```cpp
// Many issues
class Data {
    int* values;
    int size;
    
public:
    Data(int s) {
        size = s;
        values = new int[size];
    }
    
    ~Data() {
        delete[] values;
    }
    
    int getSize() { return size; }
};

void process(Data d) {  // Pass by value!
    for (int i = 0; i < d.getSize(); i++) {
        // ...
    }
}
```

**Issues:**
- No const correctness
- Missing copy/move constructors
- Raw pointers
- Pass by value (expensive)
- No const member functions

### After (Good Code)
```cpp
// Clean, safe, modern
class Data {
private:
    std::vector<int> values_;
    
public:
    explicit Data(size_t size) : values_(size) {}
    
    // Compiler-generated special members are perfect
    
    size_t size() const { return values_.size(); }
    
    const int& operator[](size_t index) const {
        return values_.at(index);
    }
    
    int& operator[](size_t index) {
        return values_.at(index);
    }
};

void process(const Data& data) {  // Const reference
    for (size_t i = 0; i < data.size(); ++i) {
        // ...
    }
}
```

**Improvements:**
- RAII with vector
- Const correctness
- Pass by const reference
- Bounds checking
- Modern C++

---

## 🚀 Quick Commands

```bash
# CMake build
mkdir build && cd build
cmake ..
cmake --build .

# With options
cmake -DCMAKE_BUILD_TYPE=Release ..
cmake --build . --parallel

# Testing
ctest --output-on-failure

# Clang-tidy
clang-tidy src/*.cpp -- -std=c++17

# Clang-format
clang-format -i src/*.cpp
```

---

## 📚 Recommended Resources

- **C++ Core Guidelines**: https://isocpp.github.io/CppCoreGuidelines/
- **cppreference**: https://en.cppreference.com/
- **Modern CMake**: https://cliutils.gitlab.io/modern-cmake/
- **C++ Standards**: https://isocpp.org/
- **Boost Libraries**: https://www.boost.org/

---

**Generated with AGOY Agent v2.3.0**
