# 🎯 Swift Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** Swift 6.0+

---

## 🎯 Language Info

- **Name:** Swift
- **Version:** 6.0+ (with Swift Concurrency)
- **Paradigm:** Protocol-oriented, Object-oriented, Functional
- **Type System:** Static with type inference and strong safety
- **Package Manager:** Swift Package Manager (SPM)
- **Platforms:** iOS, macOS, watchOS, tvOS, visionOS, Linux

---

## 🔍 Detection

### File Extensions
```
.swift         - Swift source files
.swiftpm       - Swift Package Manager
```

### Build Files
```
Package.swift      - SPM package definition
*.xcodeproj        - Xcode project
*.xcworkspace      - Xcode workspace
Podfile            - CocoaPods dependencies
Cartfile           - Carthage dependencies
```

### Project Patterns
```
Sources/
  AppName/
    Views/          ← SwiftUI views
    ViewModels/     ← View models
    Models/         ← Data models
    Services/       ← Business logic
    Network/        ← API layer
    Utils/          ← Utilities
    
Tests/
  AppNameTests/     ← Unit tests
  
Resources/          ← Assets, localization
```

---

## 🎨 Frameworks & Packages

### UIKit (Traditional iOS)

**Detection:**
```swift
import UIKit

class ViewController: UIViewController {
    override func viewDidLoad() {
        super.viewDidLoad()
    }
}
```

### SwiftUI (Modern Declarative UI)

```swift
import SwiftUI

struct ContentView: View {
    var body: some View {
        Text("Hello, World!")
            .padding()
    }
}
```

### Combine (Reactive Programming)

```swift
import Combine

class ViewModel: ObservableObject {
    @Published var data: [String] = []
    
    private var cancellables = Set<AnyCancellable>()
}
```

### async/await (Swift Concurrency)

```swift
func fetchData() async throws -> Data {
    let (data, _) = try await URLSession.shared.data(from: url)
    return data
}
```

---

## ✅ Good Code Examples

### 1. Optionals and Safe Unwrapping

**Good:**
```swift
// ✅ Proper optional handling
struct User {
    let id: UUID
    let name: String
    let email: String
    let bio: String?  // Explicitly optional
    
    func displayBio() -> String {
        // Safe unwrapping with nil coalescing
        return bio ?? "No bio available"
    }
}

// ✅ Optional binding
func processUser(_ user: User?) {
    guard let user = user else {
        print("No user provided")
        return
    }
    
    print("Processing: \(user.name)")
    
    // Optional chaining
    if let bio = user.bio {
        print("Bio: \(bio)")
    }
}

// ✅ Multiple optional bindings
func validateCredentials(email: String?, password: String?) -> Bool {
    guard let email = email,
          let password = password,
          !email.isEmpty,
          !password.isEmpty else {
        return false
    }
    
    return true
}

// ✅ Using map/flatMap with optionals
func getUserEmail(_ userId: String?) -> String? {
    return userId
        .flatMap { findUser($0) }
        .map { $0.email }
}
```

**Why it's good:**
- Explicit optional types
- Safe unwrapping with guard
- Optional chaining
- Nil coalescing for defaults
- Functional optional handling

---

### 2. Protocol-Oriented Programming

**Good:**
```swift
// ✅ Protocol-oriented design
protocol Identifiable {
    associatedtype ID: Hashable
    var id: ID { get }
}

protocol DataFetchable {
    associatedtype DataType
    func fetch() async throws -> DataType
}

// ✅ Protocol with extensions for default behavior
protocol Describable {
    var description: String { get }
}

extension Describable {
    var description: String {
        return String(describing: Self.self)
    }
}

// ✅ Composing protocols
protocol NetworkResource: Identifiable, Codable {
    var endpoint: URL { get }
}

// ✅ Protocol-based dependency injection
protocol UserRepository {
    func fetchUser(id: UUID) async throws -> User
    func saveUser(_ user: User) async throws
}

class NetworkUserRepository: UserRepository {
    private let apiClient: APIClient
    
    init(apiClient: APIClient) {
        self.apiClient = apiClient
    }
    
    func fetchUser(id: UUID) async throws -> User {
        try await apiClient.fetch(User.self, from: "/users/\(id)")
    }
    
    func saveUser(_ user: User) async throws {
        try await apiClient.post(user, to: "/users")
    }
}

// ✅ Using protocols in ViewModels
class UserViewModel: ObservableObject {
    @Published var user: User?
    
    private let repository: UserRepository  // Protocol, not concrete type
    
    init(repository: UserRepository) {
        self.repository = repository
    }
    
    func loadUser(id: UUID) async {
        do {
            user = try await repository.fetchUser(id: id)
        } catch {
            print("Error loading user: \(error)")
        }
    }
}
```

**Why it's good:**
- Protocol-oriented architecture
- Default implementations
- Testable with protocol injection
- Flexible and composable
- Clear contracts

---

### 3. Memory Management and Reference Cycles

**Good:**
```swift
// ✅ Avoiding retain cycles with weak/unowned
class NetworkManager {
    typealias CompletionHandler = (Result<Data, Error>) -> Void
    
    func fetchData(from url: URL, completion: @escaping CompletionHandler) {
        URLSession.shared.dataTask(with: url) { [weak self] data, response, error in
            guard let self = self else { return }
            
            if let error = error {
                completion(.failure(error))
                return
            }
            
            guard let data = data else {
                completion(.failure(NetworkError.noData))
                return
            }
            
            completion(.success(data))
        }.resume()
    }
}

// ✅ Closures with capture lists
class ViewController: UIViewController {
    private var data: [String] = []
    
    func loadData() {
        DataService.fetch { [weak self] result in
            guard let self = self else { return }
            
            switch result {
            case .success(let items):
                self.data = items
                self.tableView.reloadData()
            case .failure(let error):
                self.showError(error)
            }
        }
    }
    
    func setupTimer() {
        Timer.scheduledTimer(withTimeInterval: 1.0, repeats: true) { [weak self] timer in
            self?.updateUI()
        }
    }
}

// ✅ Using unowned when guaranteed non-nil
class Parent {
    var child: Child?
    
    init() {
        child = Child(parent: self)
    }
}

class Child {
    unowned let parent: Parent  // Parent always outlives Child
    
    init(parent: Parent) {
        self.parent = parent
    }
}

// ✅ Avoiding retain cycles in SwiftUI
struct ProfileView: View {
    @StateObject private var viewModel: ProfileViewModel
    
    var body: some View {
        VStack {
            Text(viewModel.userName)
            
            Button("Load Data") {
                Task {
                    await viewModel.loadData()
                }
            }
        }
    }
}
```

**Why it's good:**
- Proper weak/unowned usage
- Capture lists in closures
- Prevents memory leaks
- Clear ownership semantics
- SwiftUI property wrappers

---

### 4. Swift Concurrency (async/await)

**Good:**
```swift
// ✅ Modern async/await patterns
actor DataCache {
    private var cache: [String: Data] = [:]
    
    func data(for key: String) -> Data? {
        cache[key]
    }
    
    func store(_ data: Data, for key: String) {
        cache[key] = data
    }
}

// ✅ Async functions with error handling
enum APIError: Error {
    case invalidURL
    case invalidResponse
    case decodingError
}

class APIService {
    private let cache = DataCache()
    
    func fetchUser(id: UUID) async throws -> User {
        let url = URL(string: "https://api.example.com/users/\(id)")!
        
        // Check cache first
        if let cachedData = await cache.data(for: id.uuidString) {
            return try JSONDecoder().decode(User.self, from: cachedData)
        }
        
        // Fetch from network
        let (data, response) = try await URLSession.shared.data(from: url)
        
        guard let httpResponse = response as? HTTPURLResponse,
              (200...299).contains(httpResponse.statusCode) else {
            throw APIError.invalidResponse
        }
        
        // Cache the result
        await cache.store(data, for: id.uuidString)
        
        return try JSONDecoder().decode(User.self, from: data)
    }
}

// ✅ Parallel async operations
func fetchMultipleUsers(ids: [UUID]) async throws -> [User] {
    try await withThrowingTaskGroup(of: User.self) { group in
        for id in ids {
            group.addTask {
                try await APIService().fetchUser(id: id)
            }
        }
        
        var users: [User] = []
        for try await user in group {
            users.append(user)
        }
        return users
    }
}

// ✅ Async sequences
func fetchUserStream() -> AsyncStream<User> {
    AsyncStream { continuation in
        Task {
            for i in 0..<10 {
                try? await Task.sleep(nanoseconds: 1_000_000_000)
                let user = User(id: UUID(), name: "User \(i)", email: "user\(i)@example.com", bio: nil)
                continuation.yield(user)
            }
            continuation.finish()
        }
    }
}

// ✅ Using in SwiftUI
struct UsersView: View {
    @State private var users: [User] = []
    
    var body: some View {
        List(users) { user in
            Text(user.name)
        }
        .task {
            await loadUsers()
        }
    }
    
    func loadUsers() async {
        do {
            let ids = [UUID(), UUID(), UUID()]
            users = try await fetchMultipleUsers(ids: ids)
        } catch {
            print("Error loading users: \(error)")
        }
    }
}
```

**Why it's good:**
- Modern concurrency model
- Actor for thread safety
- Proper error handling
- Parallel operations with TaskGroup
- Async streams
- SwiftUI integration

---

### 5. Value Types and Copy-on-Write

**Good:**
```swift
// ✅ Value types for data models
struct User: Identifiable, Codable {
    let id: UUID
    var name: String
    var email: String
    var bio: String?
    
    // Computed properties
    var isValid: Bool {
        !name.isEmpty && !email.isEmpty
    }
}

// ✅ Immutability by default
struct Point {
    let x: Double
    let y: Double
    
    func distance(to other: Point) -> Double {
        let dx = x - other.x
        let dy = y - other.y
        return sqrt(dx * dx + dy * dy)
    }
}

// ✅ Copy-on-write optimization for collections
struct UserCollection {
    private var storage: [User] = []
    
    var count: Int {
        storage.count
    }
    
    mutating func append(_ user: User) {
        storage.append(user)
    }
    
    subscript(index: Int) -> User {
        get { storage[index] }
        set { storage[index] = newValue }
    }
}

// ✅ Enums with associated values
enum Result<Success, Failure: Error> {
    case success(Success)
    case failure(Failure)
    
    var value: Success? {
        if case .success(let value) = self {
            return value
        }
        return nil
    }
    
    var error: Failure? {
        if case .failure(let error) = self {
            return error
        }
        return nil
    }
}

enum NetworkResponse {
    case loading
    case success(Data)
    case failure(Error)
    case empty
    
    var isLoading: Bool {
        if case .loading = self { return true }
        return false
    }
}

// ✅ Using value types in SwiftUI
struct UserProfileView: View {
    let user: User  // Immutable value type
    
    var body: some View {
        VStack(alignment: .leading) {
            Text(user.name)
                .font(.headline)
            Text(user.email)
                .font(.subheadline)
            if let bio = user.bio {
                Text(bio)
                    .font(.body)
            }
        }
        .padding()
    }
}
```

**Why it's good:**
- Value semantics
- Thread safety
- Immutability by default
- Copy-on-write optimization
- Clear data flow

---

## ❌ Bad Code Examples

### 1. Force Unwrapping and Implicitly Unwrapped Optionals

**Bad:**
```swift
// ❌ Force unwrapping everywhere
class ViewController: UIViewController {
    var user: User!  // Implicitly unwrapped optional
    
    override func viewDidLoad() {
        super.viewDidLoad()
        
        let userName = user.name  // Crash if user is nil!
        let email = getUserEmail()!  // Crash if nil!
        
        nameLabel.text = userName
        emailLabel.text = email
    }
    
    func getUserEmail() -> String? {
        return user.email  // What if user is nil?
    }
}

// ❌ Using try! everywhere
func loadData() {
    let data = try! JSONDecoder().decode(User.self, from: jsonData)  // Crash!
    let url = URL(string: urlString)!  // Crash if invalid URL!
}
```

**Why it's bad:**
- Guaranteed crashes at runtime
- No error handling
- Unsafe assumptions
- Not defensive programming

**Better:**
```swift
// ✅ Safe optional handling
class ViewController: UIViewController {
    var user: User?  // Proper optional
    
    override func viewDidLoad() {
        super.viewDidLoad()
        
        guard let user = user else {
            showError("User not available")
            return
        }
        
        nameLabel.text = user.name
        
        if let email = getUserEmail() {
            emailLabel.text = email
        }
    }
    
    func getUserEmail() -> String? {
        return user?.email
    }
}

// ✅ Proper error handling
func loadData() {
    do {
        let data = try JSONDecoder().decode(User.self, from: jsonData)
        process(data)
    } catch {
        handleError(error)
    }
    
    guard let url = URL(string: urlString) else {
        print("Invalid URL")
        return
    }
}
```

---

### 2. Retain Cycles and Memory Leaks

**Bad:**
```swift
// ❌ Strong reference cycle
class ViewController: UIViewController {
    var completion: (() -> Void)?
    
    func setup() {
        completion = {
            self.updateUI()  // Strong reference to self!
        }
    }
}

// ❌ Delegate without weak
protocol DataDelegate {
    func dataDidUpdate()
}

class DataManager {
    var delegate: DataDelegate?  // Should be weak!
}

// ❌ Closure capturing self strongly
class ImageLoader {
    var image: UIImage?
    
    func loadImage(from url: URL) {
        URLSession.shared.dataTask(with: url) { data, _, _ in
            self.image = UIImage(data: data!)  // Strong self, force unwrap!
        }.resume()
    }
}
```

**Why it's bad:**
- Memory leaks
- Retain cycles
- Objects never deallocated
- Memory pressure

**Better:**
```swift
// ✅ Weak self in closures
class ViewController: UIViewController {
    var completion: (() -> Void)?
    
    func setup() {
        completion = { [weak self] in
            self?.updateUI()
        }
    }
}

// ✅ Weak delegate
protocol DataDelegate: AnyObject {
    func dataDidUpdate()
}

class DataManager {
    weak var delegate: DataDelegate?
}

// ✅ Safe closure capture
class ImageLoader {
    var image: UIImage?
    
    func loadImage(from url: URL) {
        URLSession.shared.dataTask(with: url) { [weak self] data, _, error in
            guard let self = self,
                  let data = data,
                  let image = UIImage(data: data) else {
                return
            }
            
            self.image = image
        }.resume()
    }
}
```

---

### 3. Massive View Controllers

**Bad:**
```swift
// ❌ Massive View Controller
class UserViewController: UIViewController {
    var users: [User] = []
    
    override func viewDidLoad() {
        super.viewDidLoad()
        loadUsers()
        setupUI()
        configureNavigationBar()
        setupConstraints()
    }
    
    func loadUsers() {
        // Network code in view controller
        URLSession.shared.dataTask(with: URL(string: "...")!) { data, _, _ in
            let users = try! JSONDecoder().decode([User].self, from: data!)
            DispatchQueue.main.async {
                self.users = users
                self.tableView.reloadData()
            }
        }.resume()
    }
    
    // ... 500 more lines of mixed responsibilities
}
```

**Why it's bad:**
- Mixed responsibilities
- Hard to test
- Difficult to maintain
- No separation of concerns

**Better:**
```swift
// ✅ Separated concerns with MVVM
class UserViewModel: ObservableObject {
    @Published var users: [User] = []
    @Published var isLoading = false
    @Published var error: Error?
    
    private let repository: UserRepository
    
    init(repository: UserRepository) {
        self.repository = repository
    }
    
    func loadUsers() async {
        isLoading = true
        defer { isLoading = false }
        
        do {
            users = try await repository.fetchUsers()
        } catch {
            self.error = error
        }
    }
}

struct UserView: View {
    @StateObject private var viewModel: UserViewModel
    
    var body: some View {
        List(viewModel.users) { user in
            UserRow(user: user)
        }
        .task {
            await viewModel.loadUsers()
        }
    }
}
```

---

### 4. Ignoring Value Semantics

**Bad:**
```swift
// ❌ Using classes for simple data
class User {  // Should be struct!
    var id: UUID
    var name: String
    var email: String
    
    init(id: UUID, name: String, email: String) {
        self.id = id
        self.name = name
        self.email = email
    }
}

// ❌ Shared mutable state
class GlobalState {
    static let shared = GlobalState()  // Singleton with mutable state
    
    var currentUser: User?
    var settings: [String: Any] = [:]
}
```

**Why it's bad:**
- Reference semantics where value semantics better
- Shared mutable state
- Threading issues
- Hard to reason about

**Better:**
```swift
// ✅ Value types for data
struct User: Identifiable {
    let id: UUID
    var name: String
    var email: String
}

// ✅ Immutable environment objects in SwiftUI
struct AppState {
    var currentUser: User?
    var settings: Settings
}

class AppEnvironment: ObservableObject {
    @Published var state: AppState
    
    init(state: AppState) {
        self.state = state
    }
}
```

---

### 5. Blocking Main Thread

**Bad:**
```swift
// ❌ Heavy work on main thread
class DataProcessor {
    func processLargeFile() {
        let data = try! Data(contentsOf: fileURL)  // Blocks!
        
        for item in largeArray {
            // Heavy processing on main thread
            processItem(item)
        }
        
        Thread.sleep(forTimeInterval: 2)  // Never do this!
        
        updateUI()
    }
}
```

**Why it's bad:**
- UI freezes
- Poor user experience
- App feels unresponsive
- Potential watchdog timeout

**Better:**
```swift
// ✅ Async work off main thread
actor DataProcessor {
    func processLargeFile() async throws -> [ProcessedItem] {
        let data = try await loadData()
        
        return try await withThrowingTaskGroup(of: ProcessedItem.self) { group in
            for item in largeArray {
                group.addTask {
                    try await self.processItem(item)
                }
            }
            
            var results: [ProcessedItem] = []
            for try await result in group {
                results.append(result)
            }
            return results
        }
    }
    
    private func loadData() async throws -> Data {
        try await Task.detached(priority: .background) {
            try Data(contentsOf: self.fileURL)
        }.value
    }
}
```

---

## 📋 Best Practices

### Optionals & Safety
- **Use optional binding** (guard let, if let)
- **Avoid force unwrapping** (!)
- **Use nil coalescing** for defaults
- **Optional chaining** for safe access
- **Guard statements** for early exits

### Memory Management
- **weak for delegates** to avoid cycles
- **weak self in closures** when needed
- **unowned when guaranteed** non-nil
- **Value types by default**
- **Actors for thread safety**

### Concurrency
- **async/await** for asynchronous code
- **Actors** for mutable state
- **@MainActor** for UI updates
- **Task groups** for parallel work
- **AsyncSequence** for streams

### Architecture
- **Protocol-oriented** design
- **MVVM pattern** for SwiftUI
- **Dependency injection** via protocols
- **Value types** for models
- **Separation of concerns**

### SwiftUI
- **@State for local** mutable state
- **@StateObject for** view models
- **@ObservedObject for** passed objects
- **@EnvironmentObject for** shared state
- **.task modifier** for async work

---

## 🔍 Analysis Rules

### Code Quality Checks

1. **Optional Safety**
   - Check for: Force unwrapping (!)
   - Look for: Guard statements
   - Validate: Optional handling

2. **Memory Management**
   - Check for: Retain cycles
   - Look for: Weak/unowned references
   - Validate: Closure capture lists

3. **Concurrency**
   - Check for: Main thread blocking
   - Look for: Proper async/await
   - Validate: Actor usage

4. **Architecture**
   - Check for: Massive view controllers
   - Look for: Protocol usage
   - Validate: Separation of concerns

5. **Performance**
   - Check for: Reference types overuse
   - Look for: Value semantics
   - Validate: Copy-on-write

---

## 📊 Example Analysis

### Before (Poor Code)
```swift
// Many issues
class UserView: UIViewController {
    var user: User!
    
    func loadData() {
        let url = URL(string: "https://api.example.com/user")!
        let data = try! Data(contentsOf: url)  // Blocks main thread!
        user = try! JSONDecoder().decode(User.self, from: data)
        nameLabel.text = user.name
    }
}
```

**Issues:**
- Force unwrapping everywhere
- Blocking main thread
- No error handling
- Implicitly unwrapped optional
- Synchronous network call

### After (Good Code)
```swift
// Clean, safe, async
@MainActor
class UserViewModel: ObservableObject {
    @Published var user: User?
    @Published var isLoading = false
    @Published var error: Error?
    
    private let apiService: APIService
    
    init(apiService: APIService) {
        self.apiService = apiService
    }
    
    func loadUser(id: UUID) async {
        isLoading = true
        defer { isLoading = false }
        
        do {
            user = try await apiService.fetchUser(id: id)
        } catch {
            self.error = error
        }
    }
}
```

**Improvements:**
- No force unwrapping
- Async/await for network
- Proper error handling
- Proper optionals
- ObservableObject for SwiftUI
- Testable architecture

---

## 🚀 Quick Commands

```bash
# Swift Package Manager
swift package init
swift build
swift test
swift run

# Xcode command line
xcodebuild -scheme MyApp build
xcodebuild test -scheme MyApp

# SwiftLint
swiftlint
swiftlint --fix

# Swift Format
swift-format format --in-place Sources/
```

---

## 📚 Recommended Resources

- **Swift.org**: https://swift.org/
- **Swift Book**: https://docs.swift.org/swift-book/
- **Apple Developer**: https://developer.apple.com/swift/
- **Swift Evolution**: https://github.com/apple/swift-evolution
- **Swift Forums**: https://forums.swift.org/

---

**Generated with AGOY Agent v2.3.0**
