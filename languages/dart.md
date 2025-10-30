# 🎯 Dart/Flutter Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** Dart 3.0+ / Flutter 3.10+

---

## 🎯 Language Info

- **Name:** Dart
- **Version:** 3.0+ (null safety)
- **Framework:** Flutter 3.10+
- **Paradigm:** Multi-paradigm (OOP, Functional, Reactive)
- **Type System:** Static with type inference and null safety
- **Package Manager:** Pub
- **Platforms:** Mobile (iOS/Android), Web, Desktop (Windows/Mac/Linux)

---

## 🔍 Detection

### File Extensions
```
.dart          - Dart source files
.g.dart        - Generated files
.freezed.dart  - Freezed generated
```

### Build Files
```
pubspec.yaml       - Package configuration
pubspec.lock       - Dependency lock file
analysis_options.yaml - Linter configuration
build.yaml         - Build configuration
.packages          - Package cache
```

### Project Patterns
```
lib/
  main.dart        ← Entry point
  app.dart         ← App configuration
  
  models/          ← Data models
  screens/         ← UI screens
  widgets/         ← Reusable widgets
  services/        ← Business logic
  providers/       ← State management
  repositories/    ← Data layer
  utils/           ← Utilities
  
test/              ← Unit tests
  widget_test.dart
  
integration_test/  ← Integration tests
```

---

## 🎨 Frameworks & Packages

### Flutter SDK

**Detection:**
```dart
// Detection markers:
import 'package:flutter/material.dart';
import 'package:flutter/widgets.dart';

void main() {
  runApp(MyApp());
}

class MyApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(...);
  }
}
```

### State Management

**Provider**
```dart
import 'package:provider/provider.dart';

class Counter extends ChangeNotifier {
  int _count = 0;
  int get count => _count;
  
  void increment() {
    _count++;
    notifyListeners();
  }
}
```

**Riverpod**
```dart
import 'package:flutter_riverpod/flutter_riverpod.dart';

final counterProvider = StateProvider((ref) => 0);
```

**Bloc**
```dart
import 'package:flutter_bloc/flutter_bloc.dart';

class CounterBloc extends Bloc<CounterEvent, int> {
  CounterBloc() : super(0);
}
```

### Database

**Drift (SQLite)**
```dart
import 'package:drift/drift.dart';

@DriftDatabase(tables: [Users, Tasks])
class AppDatabase extends _$AppDatabase {}
```

**Hive**
```dart
import 'package:hive/hive.dart';

@HiveType(typeId: 0)
class Person extends HiveObject {}
```

### Navigation

**Go Router**
```dart
import 'package:go_router/go_router.dart';

final router = GoRouter(routes: [...]);
```

---

## ✅ Good Code Examples

### 1. Null Safety and Proper Types

**Good:**
```dart
// ✅ Embrace null safety
class UserProfile {
  final String id;
  final String name;
  final String? bio; // Nullable
  final DateTime createdAt;
  
  const UserProfile({
    required this.id,
    required this.name,
    this.bio,
    required this.createdAt,
  });
  
  // Factory constructor with proper null handling
  factory UserProfile.fromJson(Map<String, dynamic> json) {
    return UserProfile(
      id: json['id'] as String,
      name: json['name'] as String,
      bio: json['bio'] as String?,
      createdAt: DateTime.parse(json['created_at'] as String),
    );
  }
  
  // Copy with method for immutability
  UserProfile copyWith({
    String? name,
    String? bio,
  }) {
    return UserProfile(
      id: id,
      name: name ?? this.name,
      bio: bio ?? this.bio,
      createdAt: createdAt,
    );
  }
}
```

**Why it's good:**
- Proper null safety with `?` and `!`
- Required parameters marked explicitly
- Immutable design with `final`
- Type-safe JSON parsing
- Copy with method for updates

---

### 2. Stateless vs Stateful Widgets

**Good:**
```dart
// ✅ Use StatelessWidget when no internal state
class UserCard extends StatelessWidget {
  final User user;
  final VoidCallback onTap;
  
  const UserCard({
    super.key,
    required this.user,
    required this.onTap,
  });
  
  @override
  Widget build(BuildContext context) {
    return Card(
      child: ListTile(
        title: Text(user.name),
        subtitle: Text(user.email),
        onTap: onTap,
      ),
    );
  }
}

// ✅ Use StatefulWidget only when managing state
class CounterWidget extends StatefulWidget {
  const CounterWidget({super.key});
  
  @override
  State<CounterWidget> createState() => _CounterWidgetState();
}

class _CounterWidgetState extends State<CounterWidget> {
  int _counter = 0;
  
  void _increment() {
    setState(() {
      _counter++;
    });
  }
  
  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        Text('Count: $_counter'),
        ElevatedButton(
          onPressed: _increment,
          child: const Text('Increment'),
        ),
      ],
    );
  }
}
```

**Why it's good:**
- Correct widget type for use case
- const constructors for performance
- Proper state management
- Clear separation of concerns

---

### 3. Async/Await and Error Handling

**Good:**
```dart
// ✅ Proper async operations with error handling
class UserRepository {
  final ApiClient _client;
  
  const UserRepository(this._client);
  
  Future<Result<User>> fetchUser(String id) async {
    try {
      final response = await _client.get('/users/$id');
      
      if (response.statusCode == 200) {
        final user = User.fromJson(response.data);
        return Result.success(user);
      } else {
        return Result.failure(
          ApiException('Failed to fetch user: ${response.statusCode}'),
        );
      }
    } on NetworkException catch (e) {
      return Result.failure(NetworkException('No internet connection'));
    } catch (e) {
      return Result.failure(Exception('Unexpected error: $e'));
    }
  }
}

// Result type for explicit error handling
sealed class Result<T> {
  const Result();
}

class Success<T> extends Result<T> {
  final T value;
  const Success(this.value);
}

class Failure<T> extends Result<T> {
  final Exception error;
  const Failure(this.error);
}
```

**Why it's good:**
- Explicit error handling
- Type-safe results
- Proper exception catching
- No silent failures

---

### 4. Stream Usage

**Good:**
```dart
// ✅ Proper stream usage for reactive data
class ChatService {
  final FirebaseFirestore _firestore;
  
  ChatService(this._firestore);
  
  // Stream for real-time updates
  Stream<List<Message>> watchMessages(String chatId) {
    return _firestore
        .collection('chats')
        .doc(chatId)
        .collection('messages')
        .orderBy('timestamp', descending: true)
        .limit(50)
        .snapshots()
        .map((snapshot) => snapshot.docs
            .map((doc) => Message.fromFirestore(doc))
            .toList());
  }
  
  // StreamBuilder usage in widget
  Widget buildMessageList(String chatId) {
    return StreamBuilder<List<Message>>(
      stream: watchMessages(chatId),
      builder: (context, snapshot) {
        if (snapshot.hasError) {
          return ErrorWidget(snapshot.error!);
        }
        
        if (!snapshot.hasData) {
          return const CircularProgressIndicator();
        }
        
        final messages = snapshot.data!;
        return ListView.builder(
          itemCount: messages.length,
          itemBuilder: (context, index) {
            return MessageTile(message: messages[index]);
          },
        );
      },
    );
  }
}
```

**Why it's good:**
- Reactive data updates
- Proper stream handling
- Error state handling
- Loading state consideration

---

### 5. Const Constructors for Performance

**Good:**
```dart
// ✅ Use const for immutable widgets
class AppTheme {
  static const primaryColor = Color(0xFF2196F3);
  static const secondaryColor = Color(0xFFFFC107);
  
  static const textTheme = TextTheme(
    headlineLarge: TextStyle(
      fontSize: 32,
      fontWeight: FontWeight.bold,
    ),
    bodyMedium: TextStyle(
      fontSize: 16,
    ),
  );
}

class AppBar extends StatelessWidget implements PreferredSizeWidget {
  final String title;
  
  const AppBar({
    super.key,
    required this.title,
  });
  
  @override
  Widget build(BuildContext context) {
    return AppBar(
      title: Text(title),
      backgroundColor: AppTheme.primaryColor,
    );
  }
  
  @override
  Size get preferredSize => const Size.fromHeight(56);
}
```

**Why it's good:**
- Const values prevent unnecessary rebuilds
- Better performance
- Compile-time constants
- Memory efficient

---

## ❌ Bad Code Examples

### 1. setState Overuse

**Bad:**
```dart
// ❌ setState for complex state management
class ComplexForm extends StatefulWidget {
  @override
  _ComplexFormState createState() => _ComplexFormState();
}

class _ComplexFormState extends State<ComplexForm> {
  String _name = '';
  String _email = '';
  String _phone = '';
  bool _isLoading = false;
  String? _error;
  
  void _submit() {
    setState(() {
      _isLoading = true;
      _error = null;
    });
    
    // Many setState calls scattered everywhere
    apiCall().then((result) {
      setState(() {
        _isLoading = false;
      });
    }).catchError((e) {
      setState(() {
        _isLoading = false;
        _error = e.toString();
      });
    });
  }
  
  @override
  Widget build(BuildContext context) {
    return Form(...); // Complex form UI
  }
}
```

**Why it's bad:**
- setState doesn't scale well
- Hard to test
- Difficult to share state
- Rebuild entire widget tree

**Better:**
```dart
// ✅ Use proper state management
class FormNotifier extends ChangeNotifier {
  String _name = '';
  String _email = '';
  String _phone = '';
  bool _isLoading = false;
  String? _error;
  
  // Getters
  bool get isLoading => _isLoading;
  String? get error => _error;
  
  Future<void> submit() async {
    _isLoading = true;
    _error = null;
    notifyListeners();
    
    try {
      await apiCall();
      _isLoading = false;
      notifyListeners();
    } catch (e) {
      _isLoading = false;
      _error = e.toString();
      notifyListeners();
    }
  }
}

// In widget
class ComplexForm extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return ChangeNotifierProvider(
      create: (_) => FormNotifier(),
      child: FormView(),
    );
  }
}
```

---

### 2. Not Using Const

**Bad:**
```dart
// ❌ Missing const everywhere
class HomePage extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Home'), // Not const
      ),
      body: Center(
        child: Column(
          children: [
            Text('Welcome'), // Not const
            SizedBox(height: 16), // Not const
            ElevatedButton(
              onPressed: () {},
              child: Text('Click Me'), // Not const
            ),
          ],
        ),
      ),
    );
  }
}
```

**Why it's bad:**
- Unnecessary widget rebuilds
- Poor performance
- Higher memory usage

**Better:**
```dart
// ✅ Use const wherever possible
class HomePage extends StatelessWidget {
  const HomePage({super.key});
  
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Home'),
      ),
      body: Center(
        child: Column(
          children: const [
            Text('Welcome'),
            SizedBox(height: 16),
            _ActionButton(),
          ],
        ),
      ),
    );
  }
}

class _ActionButton extends StatelessWidget {
  const _ActionButton();
  
  @override
  Widget build(BuildContext context) {
    return ElevatedButton(
      onPressed: () {},
      child: const Text('Click Me'),
    );
  }
}
```

---

### 3. Memory Leaks with Controllers

**Bad:**
```dart
// ❌ Not disposing controllers
class MyWidget extends StatefulWidget {
  @override
  _MyWidgetState createState() => _MyWidgetState();
}

class _MyWidgetState extends State<MyWidget> {
  final TextEditingController _controller = TextEditingController();
  final ScrollController _scrollController = ScrollController();
  
  @override
  Widget build(BuildContext context) {
    return TextField(controller: _controller);
  }
  // Missing dispose!
}
```

**Why it's bad:**
- Memory leaks
- Resources not released
- Performance degradation

**Better:**
```dart
// ✅ Properly dispose resources
class MyWidget extends StatefulWidget {
  const MyWidget({super.key});
  
  @override
  State<MyWidget> createState() => _MyWidgetState();
}

class _MyWidgetState extends State<MyWidget> {
  late final TextEditingController _controller;
  late final ScrollController _scrollController;
  
  @override
  void initState() {
    super.initState();
    _controller = TextEditingController();
    _scrollController = ScrollController();
  }
  
  @override
  void dispose() {
    _controller.dispose();
    _scrollController.dispose();
    super.dispose();
  }
  
  @override
  Widget build(BuildContext context) {
    return TextField(controller: _controller);
  }
}
```

---

### 4. Ignoring Null Safety

**Bad:**
```dart
// ❌ Using ! everywhere
class User {
  String? name;
  String? email;
  
  void display() {
    print(name!); // Can crash!
    print(email!); // Can crash!
  }
}

User getUser(Map<String, dynamic> json) {
  return User()
    ..name = json['name']
    ..email = json['email'];
}
```

**Why it's bad:**
- Null pointer exceptions at runtime
- Defeats purpose of null safety
- Fragile code

**Better:**
```dart
// ✅ Embrace null safety
class User {
  final String name;
  final String? email; // Explicitly nullable
  
  const User({
    required this.name,
    this.email,
  });
  
  void display() {
    print(name); // Safe
    print(email ?? 'No email'); // Safe with default
  }
}

User? getUserSafely(Map<String, dynamic> json) {
  final name = json['name'] as String?;
  if (name == null) return null;
  
  return User(
    name: name,
    email: json['email'] as String?,
  );
}
```

---

### 5. Blocking UI Thread

**Bad:**
```dart
// ❌ Heavy computation on main thread
class ImageProcessor extends StatelessWidget {
  final File imageFile;
  
  @override
  Widget build(BuildContext context) {
    // This blocks UI!
    final processedImage = _processImage(imageFile);
    
    return Image.memory(processedImage);
  }
  
  Uint8List _processImage(File file) {
    // Heavy image processing...
    return file.readAsBytesSync();
  }
}
```

**Why it's bad:**
- UI freezes
- Poor user experience
- App appears unresponsive

**Better:**
```dart
// ✅ Use compute for heavy operations
class ImageProcessor extends StatelessWidget {
  final File imageFile;
  
  const ImageProcessor({super.key, required this.imageFile});
  
  @override
  Widget build(BuildContext context) {
    return FutureBuilder<Uint8List>(
      future: _processImageAsync(imageFile),
      builder: (context, snapshot) {
        if (snapshot.hasData) {
          return Image.memory(snapshot.data!);
        }
        return const CircularProgressIndicator();
      },
    );
  }
  
  Future<Uint8List> _processImageAsync(File file) async {
    return compute(_processImage, file);
  }
  
  static Uint8List _processImage(File file) {
    // Heavy image processing on isolate
    return file.readAsBytesSync();
  }
}
```

---

## 📋 Best Practices

### Widget Design
- **Prefer StatelessWidget** when possible
- **Use const constructors** for performance
- **Break widgets into smaller pieces** for reusability
- **Extract build methods** into separate widgets
- **Use composition** over inheritance

### State Management
- **Choose appropriate solution** (Provider, Riverpod, Bloc)
- **Keep state immutable** when possible
- **Don't overuse setState** for complex state
- **Separate business logic** from UI
- **Use streams** for reactive data

### Performance
- **Use const wherever possible**
- **Dispose resources** properly
- **Use compute** for heavy computations
- **Optimize images** and assets
- **Profile with DevTools**

### Null Safety
- **Embrace non-nullable by default**
- **Use `?` for truly nullable values**
- **Avoid `!` operator** unless absolutely certain
- **Use null-aware operators** (`??`, `?.`)
- **Make constructors const** when possible

### Testing
- **Write widget tests** for UI components
- **Write unit tests** for business logic
- **Use integration tests** for flows
- **Mock dependencies** properly
- **Test edge cases** and error states

---

## 🔍 Analysis Rules

### Code Quality Checks

1. **Widget Structure**
   - Check for: Overuse of StatefulWidget
   - Look for: Missing const constructors
   - Validate: Proper widget composition

2. **Performance**
   - Check for: Missing const keywords
   - Look for: Proper resource disposal
   - Validate: Async operations on UI thread

3. **Null Safety**
   - Check for: Excessive use of `!` operator
   - Look for: Proper null handling
   - Validate: Required vs optional parameters

4. **State Management**
   - Check for: setState in complex widgets
   - Look for: Proper state provider usage
   - Validate: State immutability

5. **Memory Management**
   - Check for: Undisposed controllers
   - Look for: Stream subscription leaks
   - Validate: Proper cleanup in dispose

---

## 📊 Example Analysis

### Before (Poor Code)
```dart
// Many issues
class UserList extends StatefulWidget {
  @override
  _UserListState createState() => _UserListState();
}

class _UserListState extends State<UserList> {
  List<User>? users;
  
  @override
  void initState() {
    super.initState();
    loadUsers();
  }
  
  void loadUsers() {
    http.get('api/users').then((response) {
      setState(() {
        users = parseUsers(response.body);
      });
    });
  }
  
  @override
  Widget build(BuildContext context) {
    return ListView.builder(
      itemCount: users!.length, // Can crash!
      itemBuilder: (context, i) => Text(users![i].name),
    );
  }
}
```

**Issues:**
- No const usage
- Dangerous null handling with `!`
- No error handling
- No loading state
- setState for async data

### After (Good Code)
```dart
// Clean, safe, performant
class UserList extends StatelessWidget {
  const UserList({super.key});
  
  @override
  Widget build(BuildContext context) {
    return FutureBuilder<List<User>>(
      future: context.read<UserRepository>().fetchUsers(),
      builder: (context, snapshot) {
        if (snapshot.hasError) {
          return ErrorView(error: snapshot.error!);
        }
        
        if (!snapshot.hasData) {
          return const CircularProgressIndicator();
        }
        
        final users = snapshot.data!;
        return ListView.builder(
          itemCount: users.length,
          itemBuilder: (context, index) {
            return UserTile(user: users[index]);
          },
        );
      },
    );
  }
}

class UserTile extends StatelessWidget {
  final User user;
  
  const UserTile({super.key, required this.user});
  
  @override
  Widget build(BuildContext context) {
    return ListTile(title: Text(user.name));
  }
}
```

**Improvements:**
- Stateless widget
- Const constructors
- Proper error handling
- Loading states
- Safe null handling
- Separated concerns

---

## 🚀 Quick Commands

```bash
# Create new Flutter project
flutter create my_app

# Run app
flutter run

# Hot reload
r (in terminal)

# Hot restart
R (in terminal)

# Build release
flutter build apk
flutter build ios
flutter build web

# Run tests
flutter test

# Analyze code
flutter analyze

# Format code
dart format lib/

# Generate code
flutter pub run build_runner build

# Clean build
flutter clean
```

---

## 📚 Recommended Resources

- **Flutter Documentation**: https://docs.flutter.dev/
- **Dart Language Tour**: https://dart.dev/language
- **Flutter Widget Catalog**: https://flutter.dev/widgets
- **Pub.dev**: https://pub.dev/
- **Flutter DevTools**: Profiling and debugging

---

**Generated with AGOY Agent v2.3.0**
