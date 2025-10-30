# 🎯 C# Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** C# 12 / .NET 8

---

## 🎯 Language Info

- **Name:** C#
- **Version:** C# 12 (.NET 8)
- **Paradigm:** Multi-paradigm (OOP, Functional, Imperative)
- **Type System:** Static with strong typing and type inference
- **Framework:** .NET 8 (cross-platform)
- **Package Manager:** NuGet

---

## 🔍 Detection

### File Extensions
```
.cs            - C# source files
.csproj        - Project file
.sln           - Solution file
.cshtml        - Razor views
.razor         - Blazor components
```

### Build Files
```
*.csproj       - Project configuration
*.sln          - Solution file
Directory.Build.props  - Build properties
global.json    - SDK version
NuGet.config   - NuGet configuration
```

### Project Patterns
```
src/
  ProjectName/
    Controllers/    ← MVC controllers
    Models/         ← Data models
    Views/          ← Razor views
    Services/       ← Business logic
    Data/           ← Entity Framework
    Program.cs      ← Entry point
    
tests/
  ProjectName.Tests/
    
obj/            ← Build output
bin/            ← Binary output
```

---

## 🎨 Frameworks & Libraries

### ASP.NET Core

**Detection:**
```csharp
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Hosting;

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/", () => "Hello World!");
app.Run();
```

### Entity Framework Core

```csharp
using Microsoft.EntityFrameworkCore;

public class ApplicationDbContext : DbContext
{
    public DbSet<User> Users { get; set; }
    public DbSet<Post> Posts { get; set; }
    
    protected override void OnConfiguring(DbContextOptionsBuilder options)
    {
        options.UseSqlServer(connectionString);
    }
}
```

### Minimal API (.NET 6+)

```csharp
var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/api/users/{id}", async (int id, AppDbContext db) =>
{
    var user = await db.Users.FindAsync(id);
    return user is not null ? Results.Ok(user) : Results.NotFound();
});

app.Run();
```

---

## ✅ Good Code Examples

### 1. Dependency Injection and Services

**Good:**
```csharp
// ✅ Program.cs with proper DI setup
using Microsoft.EntityFrameworkCore;

var builder = WebApplication.CreateBuilder(args);

// ✅ Register services with proper lifetimes
builder.Services.AddDbContext<ApplicationDbContext>(options =>
    options.UseSqlServer(builder.Configuration.GetConnectionString("DefaultConnection")));

builder.Services.AddScoped<IUserRepository, UserRepository>();
builder.Services.AddScoped<IUserService, UserService>();
builder.Services.AddSingleton<ICacheService, RedisCacheService>();
builder.Services.AddTransient<IEmailService, EmailService>();

// ✅ Add controllers with views
builder.Services.AddControllersWithViews();

// ✅ Add authentication
builder.Services.AddAuthentication()
    .AddJwtBearer(options => {
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidateAudience = true,
            ValidateLifetime = true,
            ValidateIssuerSigningKey = true
        };
    });

var app = builder.Build();

// ✅ Middleware pipeline
if (app.Environment.IsDevelopment())
{
    app.UseDeveloperExceptionPage();
}
else
{
    app.UseExceptionHandler("/Home/Error");
    app.UseHsts();
}

app.UseHttpsRedirection();
app.UseStaticFiles();
app.UseRouting();
app.UseAuthentication();
app.UseAuthorization();

app.MapControllers();

app.Run();

// ✅ Service interface
public interface IUserService
{
    Task<User?> GetUserByIdAsync(int id);
    Task<IEnumerable<User>> GetAllUsersAsync();
    Task<User> CreateUserAsync(CreateUserDto dto);
    Task UpdateUserAsync(int id, UpdateUserDto dto);
    Task DeleteUserAsync(int id);
}

// ✅ Service implementation
public class UserService : IUserService
{
    private readonly IUserRepository _repository;
    private readonly ICacheService _cache;
    private readonly ILogger<UserService> _logger;
    
    public UserService(
        IUserRepository repository,
        ICacheService cache,
        ILogger<UserService> logger)
    {
        _repository = repository;
        _cache = cache;
        _logger = logger;
    }
    
    public async Task<User?> GetUserByIdAsync(int id)
    {
        var cacheKey = $"user:{id}";
        
        // Try cache first
        var cachedUser = await _cache.GetAsync<User>(cacheKey);
        if (cachedUser is not null)
        {
            return cachedUser;
        }
        
        // Fetch from database
        var user = await _repository.GetByIdAsync(id);
        
        if (user is not null)
        {
            await _cache.SetAsync(cacheKey, user, TimeSpan.FromMinutes(5));
        }
        
        return user;
    }
    
    public async Task<User> CreateUserAsync(CreateUserDto dto)
    {
        _logger.LogInformation("Creating user with email: {Email}", dto.Email);
        
        var user = new User
        {
            Name = dto.Name,
            Email = dto.Email,
            CreatedAt = DateTime.UtcNow
        };
        
        await _repository.AddAsync(user);
        await _repository.SaveChangesAsync();
        
        _logger.LogInformation("User created with ID: {Id}", user.Id);
        
        return user;
    }
}
```

**Why it's good:**
- Proper dependency injection
- Interface-based design
- Service lifetime management
- Testable architecture
- Structured logging
- Caching strategy

---

### 2. Entity Framework Core Best Practices

**Good:**
```csharp
// ✅ DbContext with proper configuration
public class ApplicationDbContext : DbContext
{
    public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options)
        : base(options)
    {
    }
    
    public DbSet<User> Users => Set<User>();
    public DbSet<Post> Posts => Set<Post>();
    public DbSet<Comment> Comments => Set<Comment>();
    
    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        base.OnModelCreating(modelBuilder);
        
        // ✅ Configure entities
        modelBuilder.Entity<User>(entity =>
        {
            entity.HasKey(e => e.Id);
            
            entity.Property(e => e.Email)
                .IsRequired()
                .HasMaxLength(256);
            
            entity.HasIndex(e => e.Email)
                .IsUnique();
            
            entity.Property(e => e.Name)
                .IsRequired()
                .HasMaxLength(100);
            
            // ✅ Configure relationships
            entity.HasMany(e => e.Posts)
                .WithOne(e => e.Author)
                .HasForeignKey(e => e.AuthorId)
                .OnDelete(DeleteBehavior.Cascade);
        });
        
        modelBuilder.Entity<Post>(entity =>
        {
            entity.HasKey(e => e.Id);
            
            entity.Property(e => e.Title)
                .IsRequired()
                .HasMaxLength(200);
            
            entity.Property(e => e.Content)
                .IsRequired();
            
            entity.HasMany(e => e.Comments)
                .WithOne(e => e.Post)
                .HasForeignKey(e => e.PostId)
                .OnDelete(DeleteBehavior.Cascade);
        });
    }
}

// ✅ Repository pattern with async operations
public interface IUserRepository
{
    Task<User?> GetByIdAsync(int id);
    Task<IEnumerable<User>> GetAllAsync();
    Task<User?> GetByEmailAsync(string email);
    Task AddAsync(User user);
    Task UpdateAsync(User user);
    Task DeleteAsync(User user);
    Task<int> SaveChangesAsync();
}

public class UserRepository : IUserRepository
{
    private readonly ApplicationDbContext _context;
    
    public UserRepository(ApplicationDbContext context)
    {
        _context = context;
    }
    
    public async Task<User?> GetByIdAsync(int id)
    {
        return await _context.Users
            .Include(u => u.Posts)
            .FirstOrDefaultAsync(u => u.Id == id);
    }
    
    public async Task<IEnumerable<User>> GetAllAsync()
    {
        return await _context.Users
            .AsNoTracking()  // ✅ Read-only query optimization
            .OrderBy(u => u.Name)
            .ToListAsync();
    }
    
    public async Task<User?> GetByEmailAsync(string email)
    {
        return await _context.Users
            .FirstOrDefaultAsync(u => u.Email == email);
    }
    
    public async Task AddAsync(User user)
    {
        await _context.Users.AddAsync(user);
    }
    
    public async Task UpdateAsync(User user)
    {
        _context.Users.Update(user);
    }
    
    public async Task DeleteAsync(User user)
    {
        _context.Users.Remove(user);
    }
    
    public async Task<int> SaveChangesAsync()
    {
        return await _context.SaveChangesAsync();
    }
}

// ✅ Using repository in service
public class UserService
{
    private readonly IUserRepository _repository;
    
    public async Task<User?> GetUserWithPostsAsync(int id)
    {
        // ✅ Single query with Include
        return await _repository.GetByIdAsync(id);
    }
    
    public async Task<bool> EmailExistsAsync(string email)
    {
        // ✅ Efficient existence check
        var user = await _repository.GetByEmailAsync(email);
        return user is not null;
    }
}
```

**Why it's good:**
- Fluent API configuration
- Proper indexes
- Eager loading to avoid N+1
- AsNoTracking for read-only
- Repository pattern
- Async all the way

---

### 3. Modern C# Features

**Good:**
```csharp
// ✅ Records for immutable data
public record User(int Id, string Name, string Email)
{
    public DateTime CreatedAt { get; init; } = DateTime.UtcNow;
}

// ✅ Record with primary constructor (C# 12)
public record CreateUserDto(string Name, string Email);

public record UpdateUserDto
{
    public required string Name { get; init; }
    public required string Email { get; init; }
}

// ✅ Nullable reference types
#nullable enable

public class UserService
{
    private readonly IUserRepository _repository;
    
    public UserService(IUserRepository repository)
    {
        _repository = repository ?? throw new ArgumentNullException(nameof(repository));
    }
    
    public async Task<User?> GetUserAsync(int id)
    {
        // ? indicates nullable return
        return await _repository.GetByIdAsync(id);
    }
    
    public async Task<User> GetRequiredUserAsync(int id)
    {
        // Non-nullable return, will throw if null
        var user = await _repository.GetByIdAsync(id);
        return user ?? throw new NotFoundException($"User {id} not found");
    }
}

// ✅ Pattern matching
public string GetUserStatus(User user) => user switch
{
    { IsActive: true, EmailVerified: true } => "Active",
    { IsActive: true, EmailVerified: false } => "Pending verification",
    { IsActive: false } => "Inactive",
    _ => "Unknown"
};

// ✅ List patterns (C# 11)
public decimal CalculateDiscount(int[] orderQuantities) => orderQuantities switch
{
    [] => 0,
    [1] => 0.05m,
    [.., >100] => 0.20m,
    [>50, ..] => 0.15m,
    _ => 0.10m
};

// ✅ Required members (C# 11)
public class User
{
    public required int Id { get; init; }
    public required string Name { get; init; }
    public required string Email { get; init; }
    public string? Bio { get; init; }  // Optional
}

// ✅ Raw string literals (C# 11)
public string GenerateSql()
{
    return """
        SELECT u.Id, u.Name, u.Email
        FROM Users u
        WHERE u.IsActive = 1
        ORDER BY u.Name
        """;
}

// ✅ File-scoped namespace (C# 10)
namespace MyApp.Services;

public class UserService
{
    // Class implementation
}

// ✅ Global using directives
// In GlobalUsings.cs
global using System;
global using System.Collections.Generic;
global using System.Linq;
global using System.Threading.Tasks;
global using Microsoft.Extensions.Logging;
```

**Why it's good:**
- Modern C# features
- Null safety
- Immutable by default (records)
- Pattern matching
- Concise syntax
- Better expressiveness

---

### 4. Async/Await Best Practices

**Good:**
```csharp
// ✅ Async all the way
public class DataService
{
    private readonly HttpClient _httpClient;
    private readonly ILogger<DataService> _logger;
    
    public DataService(
        HttpClient httpClient,
        ILogger<DataService> logger)
    {
        _httpClient = httpClient;
        _logger = logger;
    }
    
    public async Task<User?> FetchUserAsync(int id, CancellationToken cancellationToken = default)
    {
        try
        {
            var response = await _httpClient.GetAsync(
                $"/api/users/{id}",
                cancellationToken);
            
            response.EnsureSuccessStatusCode();
            
            var user = await response.Content.ReadFromJsonAsync<User>(
                cancellationToken: cancellationToken);
            
            return user;
        }
        catch (HttpRequestException ex)
        {
            _logger.LogError(ex, "Failed to fetch user {UserId}", id);
            return null;
        }
        catch (OperationCanceledException)
        {
            _logger.LogInformation("User fetch cancelled for {UserId}", id);
            throw;
        }
    }
    
    // ✅ Parallel async operations
    public async Task<IEnumerable<User>> FetchMultipleUsersAsync(
        IEnumerable<int> userIds,
        CancellationToken cancellationToken = default)
    {
        var tasks = userIds.Select(id => FetchUserAsync(id, cancellationToken));
        var users = await Task.WhenAll(tasks);
        
        return users.Where(u => u is not null)!;
    }
    
    // ✅ Using IAsyncEnumerable for streaming
    public async IAsyncEnumerable<User> StreamUsersAsync(
        [EnumeratorCancellation] CancellationToken cancellationToken = default)
    {
        var page = 1;
        const int pageSize = 100;
        
        while (true)
        {
            var users = await FetchPageAsync(page, pageSize, cancellationToken);
            
            if (!users.Any())
            {
                break;
            }
            
            foreach (var user in users)
            {
                yield return user;
            }
            
            page++;
        }
    }
    
    private async Task<IEnumerable<User>> FetchPageAsync(
        int page,
        int pageSize,
        CancellationToken cancellationToken)
    {
        var response = await _httpClient.GetAsync(
            $"/api/users?page={page}&pageSize={pageSize}",
            cancellationToken);
        
        response.EnsureSuccessStatusCode();
        
        return await response.Content.ReadFromJsonAsync<IEnumerable<User>>(
            cancellationToken: cancellationToken) ?? Enumerable.Empty<User>();
    }
}

// ✅ Using the streaming API
public class UserController : ControllerBase
{
    private readonly DataService _dataService;
    
    [HttpGet("stream")]
    public async IAsyncEnumerable<User> StreamUsers(
        [EnumeratorCancellation] CancellationToken cancellationToken)
    {
        await foreach (var user in _dataService.StreamUsersAsync(cancellationToken))
        {
            yield return user;
        }
    }
}
```

**Why it's good:**
- Async all the way
- CancellationToken support
- Proper error handling
- Parallel operations
- IAsyncEnumerable for streaming
- Resource efficiency

---

### 5. LINQ and Functional Programming

**Good:**
```csharp
// ✅ LINQ for data manipulation
public class UserAnalytics
{
    private readonly ApplicationDbContext _context;
    
    public async Task<UserStatsDto> GetUserStatsAsync(int userId)
    {
        // ✅ Efficient single query
        var stats = await _context.Users
            .Where(u => u.Id == userId)
            .Select(u => new UserStatsDto
            {
                TotalPosts = u.Posts.Count(),
                TotalComments = u.Posts.SelectMany(p => p.Comments).Count(),
                LatestPost = u.Posts
                    .OrderByDescending(p => p.CreatedAt)
                    .Select(p => p.Title)
                    .FirstOrDefault(),
                AveragePostLength = u.Posts.Average(p => p.Content.Length)
            })
            .FirstOrDefaultAsync();
        
        return stats ?? new UserStatsDto();
    }
    
    // ✅ Complex LINQ query
    public async Task<IEnumerable<PopularUserDto>> GetPopularUsersAsync(int count)
    {
        return await _context.Users
            .Where(u => u.IsActive)
            .Select(u => new
            {
                User = u,
                PostCount = u.Posts.Count(),
                CommentCount = u.Posts.SelectMany(p => p.Comments).Count()
            })
            .Where(x => x.PostCount > 10)
            .OrderByDescending(x => x.PostCount + x.CommentCount)
            .Take(count)
            .Select(x => new PopularUserDto
            {
                UserId = x.User.Id,
                Name = x.User.Name,
                PostCount = x.PostCount,
                CommentCount = x.CommentCount
            })
            .ToListAsync();
    }
    
    // ✅ Functional approach
    public IEnumerable<string> ProcessUserNames(IEnumerable<User> users)
    {
        return users
            .Where(u => u.IsActive)
            .Select(u => u.Name)
            .Where(name => !string.IsNullOrWhiteSpace(name))
            .Select(name => name.Trim().ToUpper())
            .OrderBy(name => name)
            .Distinct();
    }
    
    // ✅ GroupBy with aggregation
    public async Task<Dictionary<string, int>> GetPostsByMonthAsync(int year)
    {
        return await _context.Posts
            .Where(p => p.CreatedAt.Year == year)
            .GroupBy(p => p.CreatedAt.Month)
            .Select(g => new
            {
                Month = g.Key,
                Count = g.Count()
            })
            .ToDictionaryAsync(
                x => CultureInfo.CurrentCulture.DateTimeFormat.GetMonthName(x.Month),
                x => x.Count);
    }
}
```

**Why it's good:**
- Single query optimization
- Deferred execution
- Composable queries
- Functional programming style
- Type-safe projections
- Efficient aggregations

---

## ❌ Bad Code Examples

### 1. Not Using Async/Await Properly

**Bad:**
```csharp
// ❌ Blocking async calls
public class UserService
{
    private readonly IUserRepository _repository;
    
    public User GetUser(int id)
    {
        // Blocks thread!
        return _repository.GetByIdAsync(id).Result;
    }
    
    public void CreateUser(User user)
    {
        // Blocks thread!
        _repository.AddAsync(user).Wait();
        _repository.SaveChangesAsync().Wait();
    }
}

// ❌ async void (except event handlers)
public async void ProcessData()
{
    // Can't catch exceptions!
    // No way to await this!
    await _service.DoWorkAsync();
}
```

**Why it's bad:**
- Deadlock potential
- Blocks threads
- Can't handle exceptions
- Poor scalability

**Better:**
```csharp
// ✅ Async all the way
public class UserService
{
    private readonly IUserRepository _repository;
    
    public async Task<User?> GetUserAsync(int id)
    {
        return await _repository.GetByIdAsync(id);
    }
    
    public async Task CreateUserAsync(User user)
    {
        await _repository.AddAsync(user);
        await _repository.SaveChangesAsync();
    }
}

// ✅ async Task (not void)
public async Task ProcessDataAsync()
{
    await _service.DoWorkAsync();
}
```

---

### 2. N+1 Query Problem

**Bad:**
```csharp
// ❌ N+1 queries
public async Task<IEnumerable<UserDto>> GetUsersWithPostsAsync()
{
    var users = await _context.Users.ToListAsync();
    
    var result = new List<UserDto>();
    foreach (var user in users)  // N queries!
    {
        var posts = await _context.Posts
            .Where(p => p.AuthorId == user.Id)
            .ToListAsync();
        
        result.Add(new UserDto
        {
            Name = user.Name,
            PostCount = posts.Count
        });
    }
    
    return result;
}
```

**Why it's bad:**
- Multiple database round trips
- Poor performance
- Doesn't scale

**Better:**
```csharp
// ✅ Single query with Include
public async Task<IEnumerable<UserDto>> GetUsersWithPostsAsync()
{
    return await _context.Users
        .Include(u => u.Posts)
        .Select(u => new UserDto
        {
            Name = u.Name,
            PostCount = u.Posts.Count
        })
        .ToListAsync();
}
```

---

### 3. Not Using Dependency Injection

**Bad:**
```csharp
// ❌ Direct instantiation
public class UserController : ControllerBase
{
    public async Task<IActionResult> GetUser(int id)
    {
        // Tightly coupled!
        var context = new ApplicationDbContext();
        var repository = new UserRepository(context);
        var service = new UserService(repository);
        
        var user = await service.GetUserAsync(id);
        return Ok(user);
    }
}

// ❌ Static dependencies
public class EmailService
{
    public static void SendEmail(string to, string subject, string body)
    {
        // Can't test, can't configure
        var smtp = new SmtpClient("smtp.gmail.com");
        smtp.Send(to, subject, body);
    }
}
```

**Why it's bad:**
- Tightly coupled
- Hard to test
- No configuration
- Resource leaks

**Better:**
```csharp
// ✅ Constructor injection
public class UserController : ControllerBase
{
    private readonly IUserService _userService;
    
    public UserController(IUserService userService)
    {
        _userService = userService;
    }
    
    [HttpGet("{id}")]
    public async Task<IActionResult> GetUser(int id)
    {
        var user = await _userService.GetUserAsync(id);
        return user is not null ? Ok(user) : NotFound();
    }
}

// ✅ Interface-based service
public interface IEmailService
{
    Task SendEmailAsync(string to, string subject, string body);
}

public class SmtpEmailService : IEmailService
{
    private readonly IOptions<EmailSettings> _settings;
    
    public SmtpEmailService(IOptions<EmailSettings> settings)
    {
        _settings = settings;
    }
    
    public async Task SendEmailAsync(string to, string subject, string body)
    {
        using var client = new SmtpClient(_settings.Value.Host);
        await client.SendMailAsync(to, subject, body);
    }
}
```

---

### 4. Ignoring Null Safety

**Bad:**
```csharp
// ❌ No null checks
public class UserService
{
    public string GetUserEmail(User user)
    {
        return user.Email.ToLower();  // NullReferenceException!
    }
    
    public void ProcessUser(User user)
    {
        Console.WriteLine(user.Name.Length);  // Crash!
    }
}
```

**Why it's bad:**
- NullReferenceExceptions at runtime
- No compile-time safety
- Fragile code

**Better:**
```csharp
// ✅ Nullable reference types
#nullable enable

public class UserService
{
    public string? GetUserEmail(User? user)
    {
        return user?.Email?.ToLower();
    }
    
    public void ProcessUser(User? user)
    {
        if (user?.Name is null)
        {
            return;
        }
        
        Console.WriteLine(user.Name.Length);
    }
    
    // Or with required
    public void ProcessRequiredUser(User user)
    {
        ArgumentNullException.ThrowIfNull(user);
        ArgumentNullException.ThrowIfNull(user.Name);
        
        Console.WriteLine(user.Name.Length);
    }
}
```

---

### 5. Poor Exception Handling

**Bad:**
```csharp
// ❌ Catching everything
public async Task<User> GetUserAsync(int id)
{
    try
    {
        return await _repository.GetByIdAsync(id);
    }
    catch (Exception)
    {
        return null;  // Silent failure!
    }
}

// ❌ Using exceptions for flow control
public User? FindUser(string email)
{
    try
    {
        return _context.Users.First(u => u.Email == email);
    }
    catch (InvalidOperationException)
    {
        return null;
    }
}
```

**Why it's bad:**
- Hides real errors
- Performance overhead
- Using exceptions for control flow
- Hard to debug

**Better:**
```csharp
// ✅ Specific exception handling
public async Task<User?> GetUserAsync(int id)
{
    try
    {
        return await _repository.GetByIdAsync(id);
    }
    catch (DbException ex)
    {
        _logger.LogError(ex, "Database error fetching user {UserId}", id);
        throw;
    }
}

// ✅ Use FirstOrDefault instead of exceptions
public async Task<User?> FindUserAsync(string email)
{
    return await _context.Users
        .FirstOrDefaultAsync(u => u.Email == email);
}

// ✅ Result pattern for expected failures
public record Result<T>
{
    public bool IsSuccess { get; init; }
    public T? Value { get; init; }
    public string? Error { get; init; }
    
    public static Result<T> Success(T value) => new()
    {
        IsSuccess = true,
        Value = value
    };
    
    public static Result<T> Failure(string error) => new()
    {
        IsSuccess = false,
        Error = error
    };
}
```

---

## 📋 Best Practices

### Dependency Injection
- **Constructor injection** for required dependencies
- **Service lifetimes** (Singleton, Scoped, Transient)
- **Interface-based** design for testability
- **Options pattern** for configuration
- **Keyed services** for multiple implementations

### Async/Await
- **Async all the way** (avoid .Result or .Wait())
- **CancellationToken** support
- **ConfigureAwait(false)** in libraries
- **IAsyncEnumerable** for streaming
- **async Task not async void**

### Entity Framework
- **DbContext per request** (Scoped lifetime)
- **Include for eager loading**
- **AsNoTracking for read-only** queries
- **Projections with Select** for efficiency
- **Repository pattern** for abstraction

### Modern C#
- **Nullable reference types** enabled
- **Records for immutable** data
- **Pattern matching** for cleaner code
- **LINQ for data** manipulation
- **File-scoped namespaces**

### Testing
- **Unit tests** with xUnit/NUnit
- **Integration tests** for APIs
- **Mocking with Moq** or NSubstitute
- **Test coverage** > 80%
- **Test naming** conventions

---

## 🔍 Analysis Rules

### Code Quality Checks

1. **Async Patterns**
   - Check for: .Result, .Wait() blocking
   - Look for: async/await throughout
   - Validate: CancellationToken usage

2. **Dependency Injection**
   - Check for: new keyword in controllers
   - Look for: Constructor injection
   - Validate: Interface abstractions

3. **Database Access**
   - Check for: N+1 queries
   - Look for: Include, projections
   - Validate: AsNoTracking usage

4. **Null Safety**
   - Check for: Null reference access
   - Look for: Null checks, nullable types
   - Validate: Null annotations

5. **Exception Handling**
   - Check for: Catch-all exceptions
   - Look for: Specific exception types
   - Validate: Proper logging

---

## 📊 Example Analysis

### Before (Poor Code)
```csharp
// Many issues
public class UserController : Controller
{
    public IActionResult GetUser(int id)
    {
        var context = new AppDbContext();
        var user = context.Users.Find(id);
        return Json(user.Name);  // NullRef if not found!
    }
}
```

**Issues:**
- No DI
- Blocking Find
- No null check
- Resource leak (context)
- No error handling

### After (Good Code)
```csharp
// Clean, safe, modern
public class UserController : ControllerBase
{
    private readonly IUserService _userService;
    private readonly ILogger<UserController> _logger;
    
    public UserController(
        IUserService userService,
        ILogger<UserController> logger)
    {
        _userService = userService;
        _logger = logger;
    }
    
    [HttpGet("{id}")]
    public async Task<IActionResult> GetUser(
        int id,
        CancellationToken cancellationToken)
    {
        try
        {
            var user = await _userService.GetUserAsync(id, cancellationToken);
            
            if (user is null)
            {
                return NotFound();
            }
            
            return Ok(new { user.Id, user.Name, user.Email });
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Error fetching user {UserId}", id);
            return StatusCode(500, "An error occurred");
        }
    }
}
```

**Improvements:**
- Dependency injection
- Async/await
- Null checking
- Proper error handling
- Logging
- RESTful response

---

## 🚀 Quick Commands

```bash
# Create new project
dotnet new webapi -n MyApi
dotnet new console -n MyApp

# Restore packages
dotnet restore

# Build
dotnet build

# Run
dotnet run

# Test
dotnet test

# Add package
dotnet add package Microsoft.EntityFrameworkCore

# EF migrations
dotnet ef migrations add InitialCreate
dotnet ef database update

# Publish
dotnet publish -c Release
```

---

## 📚 Recommended Resources

- **Microsoft Docs**: https://docs.microsoft.com/dotnet/
- **ASP.NET Core**: https://docs.microsoft.com/aspnet/core/
- **Entity Framework Core**: https://docs.microsoft.com/ef/core/
- **C# Language**: https://docs.microsoft.com/dotnet/csharp/
- **NuGet**: https://www.nuget.org/

---

**Generated with AGOY Agent v2.3.0**
