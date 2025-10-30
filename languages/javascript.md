# 🚀 JavaScript Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** ES2015+ (ES6+), ESNext

---

## 🎯 Language Info

- **Name:** JavaScript
- **Version:** ES2015+ (modern), ESNext (bleeding edge)
- **Paradigm:** Multi-paradigm (OOP, Functional, Event-driven)
- **Type System:** Dynamic, loosely typed
- **Package Manager:** npm, yarn, pnpm, bun
- **Runtime:** Browser, Node.js, Deno, Bun

---

## 🔍 Detection

### File Extensions
```
.js       - JavaScript
.mjs      - ES Module
.cjs      - CommonJS
.jsx      - React JSX
```

### Build/Config Files
```
package.json      - npm project
package-lock.json - npm lock
yarn.lock         - Yarn lock
pnpm-lock.yaml    - pnpm lock
bun.lockb         - Bun lock

.eslintrc.js      - ESLint config
.prettierrc       - Prettier config
webpack.config.js - Webpack
vite.config.js    - Vite
```

### Project Patterns
```
src/              ← Source code
  components/     ← React components (if React)
  pages/          ← Pages (if Next.js/React)
  routes/         ← Routes (if Express)
  controllers/    ← Controllers (if MVC)
  
public/           ← Static assets (frontend)
node_modules/     ← Dependencies
```

---

## 🎨 Frameworks

### React

**Detection Markers:**
```javascript
// package.json dependencies:
"react": "^18.0.0"
"react-dom": "^18.0.0"

// File extensions:
.jsx

// Code markers:
import React from 'react';
import { useState, useEffect } from 'react';

function MyComponent() {
  return <div>Hello</div>;
}

export default MyComponent;
```

**Common Patterns:**
```javascript
// Functional Component with Hooks
import { useState, useEffect } from 'react';

function UserProfile({ userId }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchUser(userId).then(data => {
      setUser(data);
      setLoading(false);
    });
  }, [userId]);

  if (loading) return <div>Loading...</div>;
  return <div>{user.name}</div>;
}

// Custom Hooks
function useUser(userId) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchUser(userId)
      .then(setUser)
      .catch(setError)
      .finally(() => setLoading(false));
  }, [userId]);

  return { user, loading, error };
}
```

---

### Node.js / Express

**Detection Markers:**
```javascript
// package.json:
"express": "^4.18.0"

// Code markers:
const express = require('express');
const app = express();

app.get('/api/users', (req, res) => {
  res.json({ users: [] });
});

app.listen(3000);
```

**Common Patterns:**
```javascript
// REST API with Express
const express = require('express');
const router = express.Router();

// Middleware
router.use(express.json());
router.use(authenticateUser);

// Routes
router.get('/users', async (req, res) => {
  try {
    const users = await userService.findAll();
    res.json(users);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

router.post('/users', async (req, res) => {
  try {
    const user = await userService.create(req.body);
    res.status(201).json(user);
  } catch (error) {
    res.status(400).json({ error: error.message });
  }
});

module.exports = router;
```

---

### Next.js

**Detection Markers:**
```javascript
// package.json:
"next": "^14.0.0"

// Files:
pages/            ← Pages Router (legacy)
app/              ← App Router (new)
next.config.js    ← Config

// Code markers:
// pages/index.js
export default function Home() {
  return <h1>Hello World</h1>;
}

// app/page.js
export default function Page() {
  return <h1>Hello World</h1>;
}
```

---

### Vue.js

**Detection Markers:**
```javascript
// package.json:
"vue": "^3.0.0"

// Files:
.vue - Single File Components

// Code:
import { ref, computed } from 'vue';

export default {
  setup() {
    const count = ref(0);
    const doubled = computed(() => count.value * 2);
    return { count, doubled };
  }
}
```

---

## 📝 Naming Conventions

### Variables and Functions
```javascript
// camelCase
const userName = 'John';
let totalPrice = 0;

function calculateTotal() {
  return 100;
}

const getUserById = (id) => {
  return users.find(u => u.id === id);
};
```

### Classes and Constructors
```javascript
// PascalCase
class UserAccount {
  constructor(name) {
    this.name = name;
  }
}

class PaymentProcessor {
  process() {}
}
```

### Constants
```javascript
// UPPER_SNAKE_CASE
const MAX_RETRY_COUNT = 3;
const API_BASE_URL = 'https://api.example.com';
const DEFAULT_TIMEOUT = 5000;
```

### Files
```javascript
// kebab-case or camelCase (consistent within project)
user-service.js       // kebab-case (common)
userService.js        // camelCase (also common)

// React components: PascalCase
UserProfile.jsx
PaymentForm.jsx
```

### Private Methods/Properties (convention)
```javascript
class User {
  #privateField;  // Private field (ES2022+)
  
  _internalMethod() {  // Convention: _ prefix
    // Internal use
  }
  
  publicMethod() {
    return this._internalMethod();
  }
}
```

---

## ✅ Best Practices

### 1. Use `const` and `let`, Avoid `var`
```javascript
// ✅ Good: const for immutable bindings
const name = 'John';
const user = { name: 'John' };

// ✅ Good: let for reassignment
let count = 0;
count++;

// ❌ Bad: var has function scope issues
var x = 10;
```

---

### 2. Arrow Functions
```javascript
// ✅ Good: Arrow function for callbacks
const numbers = [1, 2, 3];
const doubled = numbers.map(n => n * 2);

// ✅ Good: Implicit return for single expression
const sum = (a, b) => a + b;

// ✅ Good: Block body when needed
const process = (data) => {
  const result = transform(data);
  return validate(result);
};

// ⚠️ Watch out: Arrow functions don't have their own `this`
class Button {
  constructor() {
    this.count = 0;
    
    // ✅ Arrow function preserves `this`
    this.element.onClick = () => {
      this.count++;
    };
    
    // ❌ Regular function loses `this`
    this.element.onClick = function() {
      this.count++;  // `this` is not the Button!
    };
  }
}
```

---

### 3. Destructuring
```javascript
// ✅ Good: Object destructuring
const { name, email, age } = user;
const { firstName = 'John' } = user;  // Default value

// ✅ Good: Array destructuring
const [first, second, ...rest] = array;

// ✅ Good: Function parameters
function createUser({ name, email, age = 18 }) {
  return { name, email, age };
}

// ✅ Good: Nested destructuring
const { 
  user: { name, email }, 
  settings: { theme } 
} = data;
```

---

### 4. Template Literals
```javascript
// ✅ Good: Template literals
const message = `Hello, ${name}!`;
const multiLine = `
  This is a
  multi-line string
`;

// ✅ Good: Tagged templates
const query = sql`
  SELECT * FROM users 
  WHERE id = ${userId}
`;

// ❌ Bad: String concatenation
const message = 'Hello, ' + name + '!';
```

---

### 5. Async/Await Over Promise Chains
```javascript
// ✅ Good: async/await
async function fetchUserData(userId) {
  try {
    const user = await fetchUser(userId);
    const posts = await fetchPosts(user.id);
    return { user, posts };
  } catch (error) {
    console.error('Error:', error);
    throw error;
  }
}

// ✅ Good: Parallel async operations
async function fetchAll() {
  const [users, posts, comments] = await Promise.all([
    fetchUsers(),
    fetchPosts(),
    fetchComments()
  ]);
  return { users, posts, comments };
}

// ❌ Bad: Promise chains (harder to read)
function fetchUserData(userId) {
  return fetchUser(userId)
    .then(user => fetchPosts(user.id))
    .then(posts => ({ user, posts }))
    .catch(error => console.error(error));
}
```

---

### 6. Array Methods
```javascript
// ✅ Good: Functional array methods
const numbers = [1, 2, 3, 4, 5];

// map - transform
const doubled = numbers.map(n => n * 2);

// filter - select
const even = numbers.filter(n => n % 2 === 0);

// reduce - aggregate
const sum = numbers.reduce((acc, n) => acc + n, 0);

// find - first match
const found = users.find(u => u.id === 5);

// some - any match
const hasAdmin = users.some(u => u.role === 'admin');

// every - all match
const allActive = users.every(u => u.active);

// ❌ Bad: Manual loops when array method would work
const doubled = [];
for (let i = 0; i < numbers.length; i++) {
  doubled.push(numbers[i] * 2);
}
```

---

### 7. Object Shorthand
```javascript
// ✅ Good: Property shorthand
const name = 'John';
const age = 30;
const user = { name, age };  // Same as { name: name, age: age }

// ✅ Good: Method shorthand
const obj = {
  // Old way:
  doSomething: function() { },
  
  // New way:
  doSomething() { }
};

// ✅ Good: Computed property names
const key = 'dynamicKey';
const obj = {
  [key]: 'value',
  [`${key}_2`]: 'value2'
};
```

---

### 8. Spread Operator
```javascript
// ✅ Good: Array spread
const arr1 = [1, 2, 3];
const arr2 = [4, 5, 6];
const combined = [...arr1, ...arr2];

// ✅ Good: Object spread (shallow clone)
const user = { name: 'John', age: 30 };
const updatedUser = { ...user, age: 31 };

// ✅ Good: Function arguments
const numbers = [1, 2, 3];
Math.max(...numbers);  // Instead of Math.max.apply(null, numbers)

// ✅ Good: Rest parameters
function sum(...numbers) {
  return numbers.reduce((a, b) => a + b, 0);
}
```

---

## 🚨 Common Issues

### Issue 1: `this` Binding Confusion
```javascript
// ❌ Bad: Lost `this` context
class Counter {
  constructor() {
    this.count = 0;
  }
  
  increment() {
    this.count++;
  }
}

const counter = new Counter();
const increment = counter.increment;
increment();  // Error! `this` is undefined

// ✅ Good: Arrow function
class Counter {
  constructor() {
    this.count = 0;
  }
  
  increment = () => {
    this.count++;
  }
}

// ✅ Good: Bind in constructor
class Counter {
  constructor() {
    this.count = 0;
    this.increment = this.increment.bind(this);
  }
  
  increment() {
    this.count++;
  }
}
```

---

### Issue 2: Not Handling Promise Rejections
```javascript
// ❌ Bad: Unhandled rejection
async function fetchData() {
  const data = await fetch('/api/data');
  return data.json();
}

// ✅ Good: Proper error handling
async function fetchData() {
  try {
    const response = await fetch('/api/data');
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    return await response.json();
  } catch (error) {
    console.error('Fetch error:', error);
    throw error;  // Re-throw or handle
  }
}
```

---

### Issue 3: Mutating State Directly (React)
```javascript
// ❌ Bad: Direct mutation
function TodoList() {
  const [todos, setTodos] = useState([]);
  
  const addTodo = (text) => {
    todos.push({ text });  // Mutates state!
    setTodos(todos);       // React won't detect change
  };
}

// ✅ Good: Create new array
function TodoList() {
  const [todos, setTodos] = useState([]);
  
  const addTodo = (text) => {
    setTodos([...todos, { text }]);  // New array
  };
}
```

---

### Issue 4: Closure Issues in Loops
```javascript
// ❌ Bad: var in loop (all callbacks see same `i`)
for (var i = 0; i < 5; i++) {
  setTimeout(() => console.log(i), 100);
}
// Prints: 5, 5, 5, 5, 5

// ✅ Good: let creates block scope
for (let i = 0; i < 5; i++) {
  setTimeout(() => console.log(i), 100);
}
// Prints: 0, 1, 2, 3, 4
```

---

### Issue 5: Not Using Optional Chaining
```javascript
// ❌ Bad: Manual null checks
const city = user && user.address && user.address.city;

// ✅ Good: Optional chaining
const city = user?.address?.city;

// ✅ Good: With function calls
const result = obj.method?.();

// ✅ Good: With array access
const item = arr?.[index];
```

---

## 🔍 Analysis Rules

### Code Quality Checks

**1. Function Complexity**
```
- Max lines per function: 50 (warning at 40)
- Cyclomatic complexity: < 10
- Max parameters: 4 (use object parameter)
- Max nesting level: 3
```

**2. Code Style**
```
- Use const/let, never var
- Prefer arrow functions for callbacks
- Use template literals over concatenation
- Use destructuring where appropriate
- Consistent semicolon usage (or not, but be consistent)
```

**3. Async Handling**
```
- Always handle promise rejections
- Use async/await over .then() chains
- Use Promise.all() for parallel operations
- Don't use async without await
```

**4. React-Specific**
```
- Don't mutate state directly
- Use keys in lists
- Extract repeated JSX into components
- Use custom hooks to share logic
- Proper dependency arrays in useEffect
```

**5. Node.js-Specific**
```
- Proper error handling middleware
- Don't block the event loop
- Use environment variables for config
- Validate inputs
- Use async/await in routes
```

---

## 🛠️ Recommended Tools

### Linting & Formatting
```bash
# ESLint - Linter
npm install --save-dev eslint
npx eslint src/**/*.js

# Prettier - Formatter
npm install --save-dev prettier
npx prettier --write src/**/*.js

# Combined
npm install --save-dev eslint-config-prettier
```

### Package Management
```bash
# npm
npm install
npm run build
npm test

# Yarn
yarn install
yarn build
yarn test

# pnpm (faster)
pnpm install
pnpm build
pnpm test
```

### Testing
```bash
# Jest
npm install --save-dev jest
npm test

# Vitest (faster)
npm install --save-dev vitest
npm test
```

---

## 📊 Example Analysis

### Input Code
```javascript
function getUsers() {
  var users = [];
  fetch('/api/users').then(function(response) {
    return response.json();
  }).then(function(data) {
    users = data;
  });
  return users;
}
```

### AGOY Analysis Output
```markdown
## Code Quality: 3/10

### 🔴 Critical Issues

**1. Async Function Returns Before Data Loads**
- Severity: Critical
- Lines: 2-8
- Problem: `users` is returned before fetch completes
- Impact: Function always returns empty array

**2. Using `var` Instead of `const`/`let`**
- Severity: Medium
- Line: 2
- Recommendation: Use `const` or `let`

**3. Promise Chain Without Error Handling**
- Severity: High
- Lines: 3-7
- Problem: No `.catch()` for errors

### ✅ Refactored Code
```javascript
async function getUsers() {
  try {
    const response = await fetch('/api/users');
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    const users = await response.json();
    return users;
  } catch (error) {
    console.error('Failed to fetch users:', error);
    throw error;  // Or return default value
  }
}

// Usage:
getUsers()
  .then(users => console.log(users))
  .catch(error => console.error(error));

// Or with async/await:
try {
  const users = await getUsers();
  console.log(users);
} catch (error) {
  console.error(error);
}
```

### 📊 Improvements
- ✅ Async/await instead of promise chains
- ✅ Proper error handling
- ✅ HTTP status check
- ✅ Used const instead of var
- ✅ Clear error messages

**New Quality Score: 9/10**
```

---

## 🔗 Resources

- **MDN Web Docs:** https://developer.mozilla.org/en-US/docs/Web/JavaScript
- **JavaScript Info:** https://javascript.info/
- **Node.js Docs:** https://nodejs.org/docs/
- **React Docs:** https://react.dev/
- **Airbnb Style Guide:** https://github.com/airbnb/javascript

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
