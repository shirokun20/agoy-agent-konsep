# 💎 TypeScript Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** TypeScript 5.0+

---

## 🎯 Language Info

- **Name:** TypeScript
- **Version:** 5.0+ (5.3+ recommended)
- **Paradigm:** Multi-paradigm (OOP, Functional, Strongly typed)
- **Type System:** Static, structural (duck typing)
- **Package Manager:** npm, yarn, pnpm, bun
- **Runtime:** Compiled to JavaScript (Node.js, Browser, Deno)

---

## 🔍 Detection

### File Extensions
```
.ts       - TypeScript source
.tsx      - TypeScript + JSX (React)
.mts      - ES Module TypeScript
.cts      - CommonJS TypeScript
.d.ts     - Type declarations
```

### Build/Config Files
```
tsconfig.json         - TypeScript config
package.json          - npm project
  "devDependencies": {
    "typescript": "^5.0.0"
  }

.eslintrc.js          - ESLint config
prettier.config.js    - Prettier config
```

### Project Patterns
```
src/
  types/              ← Type definitions
  interfaces/         ← Interfaces
  models/             ← Data models
  services/           ← Business logic
  
dist/                 ← Compiled output
node_modules/         ← Dependencies
```

---

## 🎨 Frameworks

### React + TypeScript

**Detection Markers:**
```typescript
// package.json:
"@types/react": "^18.0.0"
"@types/react-dom": "^18.0.0"

// Files: .tsx extension

// Code markers:
import React, { FC, useState } from 'react';

interface Props {
  title: string;
  count?: number;
}

const MyComponent: FC<Props> = ({ title, count = 0 }) => {
  const [value, setValue] = useState<number>(0);
  return <div>{title}: {value}</div>;
};
```

**Common Patterns:**
```typescript
// Functional Component with Props Interface
interface UserCardProps {
  user: User;
  onEdit?: (user: User) => void;
  className?: string;
}

const UserCard: FC<UserCardProps> = ({ 
  user, 
  onEdit, 
  className 
}) => {
  return (
    <div className={className}>
      <h2>{user.name}</h2>
      {onEdit && (
        <button onClick={() => onEdit(user)}>
          Edit
        </button>
      )}
    </div>
  );
};

// Custom Hook with Generics
function useApi<T>(url: string) {
  const [data, setData] = useState<T | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<Error | null>(null);

  useEffect(() => {
    fetch(url)
      .then(res => res.json())
      .then(setData)
      .catch(setError)
      .finally(() => setLoading(false));
  }, [url]);

  return { data, loading, error };
}

// Usage
interface User {
  id: number;
  name: string;
}

const { data, loading, error } = useApi<User[]>('/api/users');
```

---

### Next.js + TypeScript

**Detection Markers:**
```typescript
// package.json:
"next": "^14.0.0"

// Files:
app/
  page.tsx          ← App Router pages
  layout.tsx        ← Layouts
pages/
  index.tsx         ← Pages Router (legacy)

// Code:
import { NextPage } from 'next';

const Home: NextPage = () => {
  return <h1>Hello</h1>;
};

export default Home;
```

**Common Patterns:**
```typescript
// Server Component (App Router)
async function UserList() {
  const users = await fetchUsers();
  
  return (
    <ul>
      {users.map(user => (
        <li key={user.id}>{user.name}</li>
      ))}
    </ul>
  );
}

// API Route
import { NextRequest, NextResponse } from 'next/server';

export async function GET(request: NextRequest) {
  const users = await db.user.findMany();
  return NextResponse.json(users);
}

export async function POST(request: NextRequest) {
  const body = await request.json();
  const user = await db.user.create({ data: body });
  return NextResponse.json(user, { status: 201 });
}
```

---

### Angular + TypeScript

**Detection Markers:**
```typescript
// package.json:
"@angular/core": "^17.0.0"

// Files:
*.component.ts
*.service.ts
*.module.ts

// Code:
import { Component } from '@angular/core';

@Component({
  selector: 'app-user',
  template: `<h1>{{ title }}</h1>`
})
export class UserComponent {
  title = 'User Profile';
}
```

**Common Patterns:**
```typescript
// Component with Dependency Injection
@Component({
  selector: 'app-user-list',
  templateUrl: './user-list.component.html'
})
export class UserListComponent implements OnInit {
  users: User[] = [];
  
  constructor(private userService: UserService) {}
  
  ngOnInit(): void {
    this.userService.getUsers().subscribe({
      next: (users) => this.users = users,
      error: (err) => console.error(err)
    });
  }
}

// Service with RxJS
@Injectable({ providedIn: 'root' })
export class UserService {
  private apiUrl = 'https://api.example.com/users';
  
  constructor(private http: HttpClient) {}
  
  getUsers(): Observable<User[]> {
    return this.http.get<User[]>(this.apiUrl);
  }
  
  getUserById(id: number): Observable<User> {
    return this.http.get<User>(`${this.apiUrl}/${id}`);
  }
}
```

---

### Node.js + Express + TypeScript

**Detection Markers:**
```typescript
// package.json:
"express": "^4.18.0"
"@types/express": "^4.17.0"

// Code:
import express, { Request, Response, NextFunction } from 'express';

const app = express();

app.get('/api/users', (req: Request, res: Response) => {
  res.json({ users: [] });
});
```

**Common Patterns:**
```typescript
// Type-safe Route Handlers
interface UserParams {
  id: string;
}

interface UserBody {
  name: string;
  email: string;
}

app.get(
  '/api/users/:id',
  async (
    req: Request<UserParams>,
    res: Response
  ) => {
    const userId = parseInt(req.params.id);
    const user = await userService.findById(userId);
    res.json(user);
  }
);

app.post(
  '/api/users',
  async (
    req: Request<{}, {}, UserBody>,
    res: Response
  ) => {
    const user = await userService.create(req.body);
    res.status(201).json(user);
  }
);

// Custom Error Handler
class ApiError extends Error {
  constructor(
    public statusCode: number,
    message: string
  ) {
    super(message);
  }
}

app.use((
  err: Error,
  req: Request,
  res: Response,
  next: NextFunction
) => {
  if (err instanceof ApiError) {
    res.status(err.statusCode).json({
      error: err.message
    });
  } else {
    res.status(500).json({
      error: 'Internal Server Error'
    });
  }
});
```

---

## 📝 Naming Conventions

### Variables, Functions, Properties
```typescript
// camelCase
const userName: string = 'John';
let totalPrice: number = 0;

function calculateTotal(items: Item[]): number {
  return items.reduce((sum, item) => sum + item.price, 0);
}

const getUserById = (id: number): User | undefined => {
  return users.find(u => u.id === id);
};
```

### Types, Interfaces, Classes
```typescript
// PascalCase
interface User {
  id: number;
  name: string;
}

type UserRole = 'admin' | 'user' | 'guest';

class UserAccount {
  constructor(public name: string) {}
}

enum UserStatus {
  Active,
  Inactive,
  Suspended
}
```

### Constants
```typescript
// UPPER_SNAKE_CASE
const MAX_RETRY_COUNT = 3;
const API_BASE_URL = 'https://api.example.com';
const DEFAULT_TIMEOUT_MS = 5000;
```

### Type Parameters (Generics)
```typescript
// Single uppercase letter or PascalCase
function identity<T>(value: T): T {
  return value;
}

class Container<TValue, TKey = string> {
  private items = new Map<TKey, TValue>();
}
```

### Files
```typescript
// kebab-case or PascalCase (components)
user-service.ts       // Service
UserCard.tsx          // React component
user.types.ts         // Type definitions
user.model.ts         // Data model
```

---

## ✅ Best Practices

### 1. Proper Type Annotations
```typescript
// ✅ Good: Explicit types for function parameters
function greet(name: string): string {
  return `Hello, ${name}`;
}

// ✅ Good: Return type annotation
function getUser(id: number): User | null {
  return users.find(u => u.id === id) ?? null;
}

// ⚠️ Acceptable: Inferred return type when obvious
function add(a: number, b: number) {
  return a + b;  // TypeScript infers number
}

// ❌ Bad: Using `any`
function process(data: any): any {
  return data;
}
```

---

### 2. Interface vs Type
```typescript
// ✅ Good: Interface for object shapes (extensible)
interface User {
  id: number;
  name: string;
}

interface AdminUser extends User {
  permissions: string[];
}

// ✅ Good: Type for unions, intersections, primitives
type Status = 'pending' | 'approved' | 'rejected';
type Callback = (data: string) => void;
type Result = Success | Error;

// ✅ Good: Type for complex types
type ApiResponse<T> = {
  data: T;
  error?: string;
  status: number;
};
```

---

### 3. Utility Types
```typescript
interface User {
  id: number;
  name: string;
  email: string;
  password: string;
}

// ✅ Partial - All properties optional
type PartialUser = Partial<User>;
// { id?: number; name?: string; ... }

// ✅ Required - All properties required
type RequiredUser = Required<Partial<User>>;

// ✅ Pick - Select specific properties
type UserCredentials = Pick<User, 'email' | 'password'>;
// { email: string; password: string; }

// ✅ Omit - Exclude properties
type PublicUser = Omit<User, 'password'>;
// { id: number; name: string; email: string; }

// ✅ Record - Key-value map
type UserMap = Record<number, User>;
// { [key: number]: User }

// ✅ Readonly - Immutable
type ImmutableUser = Readonly<User>;
```

---

### 4. Generics
```typescript
// ✅ Good: Generic function
function first<T>(arr: T[]): T | undefined {
  return arr[0];
}

const num = first([1, 2, 3]);      // number | undefined
const str = first(['a', 'b']);     // string | undefined

// ✅ Good: Generic class
class Repository<T> {
  private items: T[] = [];
  
  add(item: T): void {
    this.items.push(item);
  }
  
  findById(id: number): T | undefined {
    return this.items.find((item: any) => item.id === id);
  }
}

const userRepo = new Repository<User>();
userRepo.add({ id: 1, name: 'John', email: 'john@example.com' });

// ✅ Good: Generic constraints
function findById<T extends { id: number }>(
  items: T[],
  id: number
): T | undefined {
  return items.find(item => item.id === id);
}
```

---

### 5. Type Guards
```typescript
// ✅ Good: typeof guard
function processValue(value: string | number) {
  if (typeof value === 'string') {
    return value.toUpperCase();  // TypeScript knows it's string
  }
  return value.toFixed(2);       // TypeScript knows it's number
}

// ✅ Good: instanceof guard
class Dog {
  bark() { console.log('Woof!'); }
}

class Cat {
  meow() { console.log('Meow!'); }
}

function makeSound(animal: Dog | Cat) {
  if (animal instanceof Dog) {
    animal.bark();  // TypeScript knows it's Dog
  } else {
    animal.meow();  // TypeScript knows it's Cat
  }
}

// ✅ Good: Custom type guard
interface User {
  id: number;
  name: string;
}

function isUser(obj: any): obj is User {
  return (
    typeof obj === 'object' &&
    typeof obj.id === 'number' &&
    typeof obj.name === 'string'
  );
}

function processData(data: unknown) {
  if (isUser(data)) {
    console.log(data.name);  // TypeScript knows it's User
  }
}
```

---

### 6. Strict Mode
```json
// tsconfig.json
{
  "compilerOptions": {
    "strict": true,                    // Enable all strict checks
    "strictNullChecks": true,          // null/undefined must be explicit
    "strictFunctionTypes": true,       // Stricter function type checking
    "noImplicitAny": true,             // Error on implicit any
    "noImplicitThis": true,            // Error on implicit this
    "noUnusedLocals": true,            // Error on unused variables
    "noUnusedParameters": true,        // Error on unused parameters
    "noImplicitReturns": true          // Error if not all code paths return
  }
}
```

---

### 7. Async/Await with Types
```typescript
// ✅ Good: Typed async function
async function fetchUser(id: number): Promise<User> {
  const response = await fetch(`/api/users/${id}`);
  
  if (!response.ok) {
    throw new Error('Failed to fetch user');
  }
  
  const user: User = await response.json();
  return user;
}

// ✅ Good: Promise utility types
type AsyncUser = Promise<User>;
type UnwrappedUser = Awaited<Promise<User>>;  // User

// ✅ Good: Error handling
async function safeGetUser(id: number): Promise<User | null> {
  try {
    return await fetchUser(id);
  } catch (error) {
    if (error instanceof Error) {
      console.error(error.message);
    }
    return null;
  }
}
```

---

## 🚨 Common Issues

### Issue 1: Using `any` Type
```typescript
// ❌ Bad: Loses type safety
function process(data: any) {
  return data.value;  // No type checking!
}

// ✅ Good: Use generics
function process<T>(data: T): T {
  return data;
}

// ✅ Good: Use unknown for truly unknown data
function process(data: unknown) {
  if (typeof data === 'object' && data !== null) {
    // Now you can work with it safely
  }
}
```

---

### Issue 2: Not Handling Null/Undefined
```typescript
// ❌ Bad: Assuming value exists
function getUserName(user: User | undefined): string {
  return user.name;  // Error with strictNullChecks!
}

// ✅ Good: Proper null checks
function getUserName(user: User | undefined): string {
  return user?.name ?? 'Unknown';
}

// ✅ Good: Type guard
function getUserName(user: User | undefined): string {
  if (!user) return 'Unknown';
  return user.name;
}
```

---

### Issue 3: Type Assertions (as)
```typescript
// ❌ Bad: Unsafe type assertion
const user = data as User;  // Hope it's a User!
user.name.toUpperCase();    // Runtime error if not!

// ✅ Good: Type guard first
if (isUser(data)) {
  const user = data;  // TypeScript infers User
  user.name.toUpperCase();
}

// ⚠️ Acceptable: When you know for sure
const input = document.getElementById('email') as HTMLInputElement;
```

---

### Issue 4: Not Using Discriminated Unions
```typescript
// ❌ Bad: Hard to narrow type
interface Success {
  success: boolean;
  data: string;
}

interface Error {
  success: boolean;
  error: string;
}

type Result = Success | Error;

function handle(result: Result) {
  if (result.success) {
    // TypeScript can't narrow - both have success property!
    console.log(result.data);  // Error! May not exist
  }
}

// ✅ Good: Discriminated union
interface Success {
  type: 'success';
  data: string;
}

interface Error {
  type: 'error';
  error: string;
}

type Result = Success | Error;

function handle(result: Result) {
  if (result.type === 'success') {
    console.log(result.data);  // TypeScript knows it's Success!
  } else {
    console.log(result.error);  // TypeScript knows it's Error!
  }
}
```

---

### Issue 5: Ignoring Readonly
```typescript
// ❌ Bad: Mutable when should be immutable
interface Config {
  apiUrl: string;
  timeout: number;
}

function updateConfig(config: Config) {
  config.timeout = 1000;  // Mutating!
}

// ✅ Good: Readonly
interface Config {
  readonly apiUrl: string;
  readonly timeout: number;
}

function updateConfig(config: Config): Config {
  return { ...config, timeout: 1000 };  // New object
}

// ✅ Good: Readonly arrays
function process(items: readonly string[]) {
  items.push('new');  // Error! Can't modify
}
```

---

## 🔍 Analysis Rules

### Type Safety Checks

**1. Strict Mode Compliance**
```
- strict: true in tsconfig.json
- No any types (use unknown or generics)
- All null/undefined handled explicitly
- No implicit returns
```

**2. Type Coverage**
```
- Function parameters: Always typed
- Function return types: Explicit for public APIs
- Variables: Typed when not obvious
- No type assertions without validation
```

**3. Code Organization**
```
- Interfaces for object shapes
- Types for unions/intersections
- Enums for fixed sets
- Generics for reusable logic
```

**4. React-Specific**
```
- Props interfaces for all components
- Typed state in useState
- Typed custom hooks
- Proper event handler types
```

**5. API/Backend**
```
- Request/Response types
- Error types
- DTO (Data Transfer Object) types
- Validation schemas match types
```

---

## 🛠️ Recommended Tools

### TypeScript Compiler
```bash
# Install
npm install -D typescript

# Compile
npx tsc

# Watch mode
npx tsc --watch

# Check only (no emit)
npx tsc --noEmit
```

### Linting
```bash
# ESLint with TypeScript
npm install -D @typescript-eslint/parser @typescript-eslint/eslint-plugin

# Lint
npx eslint src/**/*.ts
```

### Type Checking in CI
```bash
# package.json
{
  "scripts": {
    "type-check": "tsc --noEmit",
    "lint": "eslint src/**/*.ts",
    "test": "jest"
  }
}
```

---

## 📊 Example Analysis

### Input Code
```typescript
function getUser(id) {
  const user = users.find(u => u.id == id);
  return user.name;
}
```

### AGOY Analysis Output
```markdown
## Code Quality: 2/10

### 🔴 Critical Issues

**1. Missing Type Annotations**
- Severity: Critical
- Line: 1
- Problem: Parameter `id` has implicit `any` type
- Impact: No type safety, defeats TypeScript purpose

**2. Unsafe Property Access**
- Severity: Critical
- Line: 3
- Problem: `user` may be undefined, accessing `.name` will crash
- Impact: Runtime error

**3. Weak Equality (==) Instead of Strict (===)**
- Severity: Medium
- Line: 2
- Recommendation: Use === for type-safe comparison

### ✅ Refactored Code
```typescript
interface User {
  id: number;
  name: string;
  email: string;
}

function getUser(id: number): string | null {
  const user: User | undefined = users.find(u => u.id === id);
  return user?.name ?? null;
}

// Or with explicit guard:
function getUser(id: number): string | null {
  const user: User | undefined = users.find(u => u.id === id);
  
  if (!user) {
    return null;
  }
  
  return user.name;
}

// Or throw error:
function getUser(id: number): string {
  const user: User | undefined = users.find(u => u.id === id);
  
  if (!user) {
    throw new Error(`User with id ${id} not found`);
  }
  
  return user.name;
}
```

### 📊 Improvements
- ✅ Full type annotations
- ✅ Null safety with optional chaining
- ✅ Strict equality (===)
- ✅ Clear return type
- ✅ Interface for User

**New Quality Score: 10/10**
```

---

## 🔗 Resources

- **Official Docs:** https://www.typescriptlang.org/docs/
- **TypeScript Handbook:** https://www.typescriptlang.org/docs/handbook/intro.html
- **React TypeScript:** https://react-typescript-cheatsheet.netlify.app/
- **Type Challenges:** https://github.com/type-challenges/type-challenges

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
