# 🎯 Ruby Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** Ruby 3.0+

---

## 🎯 Language Info

- **Name:** Ruby
- **Version:** 3.0+ (with YJIT JIT compiler)
- **Paradigm:** Object-oriented, Functional, Metaprogramming
- **Type System:** Dynamic with duck typing
- **Package Manager:** RubyGems / Bundler
- **Main Framework:** Ruby on Rails

---

## 🔍 Detection

### File Extensions
```
.rb            - Ruby source files
.rake          - Rake build files
.gemspec       - Gem specification
.ru            - Rack configuration
```

### Build Files
```
Gemfile         - Bundler dependency file
Gemfile.lock    - Dependency lock file
Rakefile        - Rake task definitions
config.ru       - Rack application config
.ruby-version   - Ruby version specification
```

### Project Patterns
```
app/
  controllers/  ← Controller layer
  models/       ← Model layer (Active Record)
  views/        ← View templates (ERB)
  helpers/      ← View helpers
  mailers/      ← Email mailers
  jobs/         ← Background jobs
  
config/
  routes.rb     ← Routes definition
  database.yml  ← Database config
  
db/
  migrate/      ← Database migrations
  schema.rb     ← Schema definition
  
lib/            ← Custom libraries
test/           ← Test files
spec/           ← RSpec tests
```

---

## 🎨 Frameworks & Packages

### Ruby on Rails

**Detection:**
```ruby
# Detection markers:
require 'rails'
Rails.application.routes.draw do
  # routes
end

class ApplicationController < ActionController::Base
end

class User < ApplicationRecord
end
```

### Sinatra (Lightweight)

```ruby
require 'sinatra'

get '/' do
  'Hello world!'
end
```

### RSpec (Testing)

```ruby
RSpec.describe User do
  it 'validates presence of name' do
    user = User.new
    expect(user).not_to be_valid
  end
end
```

### Sidekiq (Background Jobs)

```ruby
class HardWorker
  include Sidekiq::Worker
  
  def perform(*args)
    # Do work
  end
end
```

---

## ✅ Good Code Examples

### 1. Active Record Conventions

**Good:**
```ruby
# ✅ Following Rails naming conventions
class User < ApplicationRecord
  # Automatically maps to 'users' table
  
  # Associations with proper naming
  has_many :posts, dependent: :destroy
  has_many :comments, through: :posts
  belongs_to :organization
  
  # Validations
  validates :email, presence: true, uniqueness: true
  validates :name, presence: true, length: { minimum: 2 }
  
  # Scopes for reusable queries
  scope :active, -> { where(active: true) }
  scope :recent, -> { order(created_at: :desc).limit(10) }
  
  # Instance methods
  def full_name
    "#{first_name} #{last_name}"
  end
  
  # Class methods
  def self.find_by_email_case_insensitive(email)
    where('LOWER(email) = ?', email.downcase).first
  end
end

# Usage
users = User.active.recent
user = User.find_by(email: 'user@example.com')
user.posts.create!(title: 'New Post', body: '...')
```

**Why it's good:**
- Follows Rails conventions
- Clear associations and validations
- Reusable scopes
- Descriptive method names
- Database queries are optimized

---

### 2. RESTful Routes and Controllers

**Good:**
```ruby
# config/routes.rb
# ✅ RESTful resource routing
Rails.application.routes.draw do
  root 'home#index'
  
  resources :articles do
    resources :comments, only: [:create, :destroy]
    member do
      post :publish
      post :archive
    end
    collection do
      get :search
    end
  end
  
  namespace :admin do
    resources :users
    resources :posts
  end
  
  # API versioning
  namespace :api do
    namespace :v1 do
      resources :products, only: [:index, :show]
    end
  end
end

# app/controllers/articles_controller.rb
# ✅ Standard RESTful controller
class ArticlesController < ApplicationController
  before_action :set_article, only: [:show, :edit, :update, :destroy]
  before_action :authenticate_user!, except: [:index, :show]
  
  def index
    @articles = Article.page(params[:page]).per(20)
  end
  
  def show
    # @article set by before_action
  end
  
  def create
    @article = current_user.articles.build(article_params)
    
    if @article.save
      redirect_to @article, notice: 'Article created successfully.'
    else
      render :new, status: :unprocessable_entity
    end
  end
  
  def update
    if @article.update(article_params)
      redirect_to @article, notice: 'Article updated successfully.'
    else
      render :edit, status: :unprocessable_entity
    end
  end
  
  def destroy
    @article.destroy
    redirect_to articles_url, notice: 'Article deleted successfully.'
  end
  
  private
  
  def set_article
    @article = Article.find(params[:id])
  end
  
  def article_params
    params.require(:article).permit(:title, :body, :published)
  end
end
```

**Why it's good:**
- RESTful conventions
- Strong parameters for security
- Proper status codes
- Before actions for DRY code
- Clear separation of concerns

---

### 3. Service Objects for Business Logic

**Good:**
```ruby
# ✅ Extract complex logic into service objects
# app/services/user_registration_service.rb
class UserRegistrationService
  def initialize(user_params)
    @user_params = user_params
  end
  
  def call
    ActiveRecord::Base.transaction do
      @user = User.create!(@user_params)
      create_default_profile
      send_welcome_email
      notify_admin
      @user
    end
  rescue ActiveRecord::RecordInvalid => e
    Rails.logger.error("User registration failed: #{e.message}")
    nil
  end
  
  private
  
  attr_reader :user_params
  
  def create_default_profile
    @user.create_profile!(
      bio: 'Welcome to our platform!',
      avatar_url: default_avatar_url
    )
  end
  
  def send_welcome_email
    UserMailer.welcome_email(@user).deliver_later
  end
  
  def notify_admin
    AdminNotificationJob.perform_later(@user.id)
  end
  
  def default_avatar_url
    'https://example.com/default-avatar.png'
  end
end

# Usage in controller
class UsersController < ApplicationController
  def create
    service = UserRegistrationService.new(user_params)
    @user = service.call
    
    if @user
      redirect_to @user, notice: 'Registration successful!'
    else
      @user = User.new(user_params)
      render :new
    end
  end
  
  private
  
  def user_params
    params.require(:user).permit(:email, :password, :name)
  end
end
```

**Why it's good:**
- Single Responsibility Principle
- Testable business logic
- Transaction safety
- Error handling
- Easy to reuse

---

### 4. Ruby Idioms and Blocks

**Good:**
```ruby
# ✅ Use Ruby idioms and expressive syntax

# Blocks and iterators
users = User.where(active: true)
  .map { |user| user.email }
  .compact
  .sort

# Safe navigation operator
user&.profile&.avatar_url || default_avatar

# Symbol to proc
emails = users.map(&:email)
names = users.select(&:active?).map(&:name)

# Tap for side effects
user = User.new(params).tap do |u|
  u.created_by = current_user
  u.ip_address = request.remote_ip
end.save!

# Case statements with ranges
def grade_for_score(score)
  case score
  when 90..100 then 'A'
  when 80...90 then 'B'
  when 70...80 then 'C'
  when 60...70 then 'D'
  else 'F'
  end
end

# Guard clauses
def process_payment(amount)
  return false if amount <= 0
  return false unless user.verified?
  return false if user.balance < amount
  
  user.deduct_balance(amount)
  create_transaction(amount)
  true
end

# Memoization
def expensive_calculation
  @expensive_calculation ||= begin
    # Complex calculation
    result = compute_heavy_stuff
    result
  end
end
```

**Why it's good:**
- Idiomatic Ruby
- Readable and concise
- Safe navigation
- Proper use of blocks
- Memoization for performance

---

### 5. Testing with RSpec

**Good:**
```ruby
# ✅ Comprehensive testing with RSpec
# spec/models/user_spec.rb
RSpec.describe User, type: :model do
  describe 'associations' do
    it { should have_many(:posts).dependent(:destroy) }
    it { should belong_to(:organization) }
  end
  
  describe 'validations' do
    it { should validate_presence_of(:email) }
    it { should validate_uniqueness_of(:email).case_insensitive }
    it { should validate_length_of(:name).is_at_least(2) }
  end
  
  describe '.find_by_email_case_insensitive' do
    let!(:user) { create(:user, email: 'Test@Example.com') }
    
    it 'finds user regardless of case' do
      expect(User.find_by_email_case_insensitive('test@example.com')).to eq(user)
    end
  end
  
  describe '#full_name' do
    it 'returns combined first and last name' do
      user = User.new(first_name: 'John', last_name: 'Doe')
      expect(user.full_name).to eq('John Doe')
    end
  end
end

# spec/controllers/articles_controller_spec.rb
RSpec.describe ArticlesController, type: :controller do
  let(:user) { create(:user) }
  let(:article) { create(:article, user: user) }
  
  before { sign_in user }
  
  describe 'GET #index' do
    it 'assigns @articles' do
      get :index
      expect(assigns(:articles)).to be_present
    end
    
    it 'renders index template' do
      get :index
      expect(response).to render_template(:index)
    end
  end
  
  describe 'POST #create' do
    context 'with valid params' do
      let(:valid_params) { { article: attributes_for(:article) } }
      
      it 'creates new article' do
        expect {
          post :create, params: valid_params
        }.to change(Article, :count).by(1)
      end
      
      it 'redirects to article' do
        post :create, params: valid_params
        expect(response).to redirect_to(Article.last)
      end
    end
    
    context 'with invalid params' do
      let(:invalid_params) { { article: { title: '' } } }
      
      it 'does not create article' do
        expect {
          post :create, params: invalid_params
        }.not_to change(Article, :count)
      end
      
      it 'renders new template' do
        post :create, params: invalid_params
        expect(response).to render_template(:new)
      end
    end
  end
end
```

**Why it's good:**
- Comprehensive test coverage
- Clear test descriptions
- Proper use of let and factories
- Context blocks for scenarios
- Tests both happy and sad paths

---

## ❌ Bad Code Examples

### 1. SQL Injection and N+1 Queries

**Bad:**
```ruby
# ❌ SQL injection vulnerability
class ArticlesController < ApplicationController
  def search
    @articles = Article.where("title LIKE '%#{params[:query]}%'")
  end
end

# ❌ N+1 query problem
def show_users_with_posts
  users = User.all
  users.each do |user|
    puts "#{user.name}: #{user.posts.count} posts" # N+1!
  end
end

# ❌ Loading unnecessary data
def index
  @users = User.all # Loads ALL users into memory
end
```

**Why it's bad:**
- SQL injection vulnerability
- N+1 queries cause performance issues
- Loading all records causes memory issues

**Better:**
```ruby
# ✅ Parameterized query
class ArticlesController < ApplicationController
  def search
    @articles = Article.where('title LIKE ?', "%#{params[:query]}%")
  end
end

# ✅ Eager loading
def show_users_with_posts
  users = User.includes(:posts)
  users.each do |user|
    puts "#{user.name}: #{user.posts.count} posts"
  end
end

# ✅ Pagination
def index
  @users = User.page(params[:page]).per(50)
end
```

---

### 2. Fat Controllers and Models

**Bad:**
```ruby
# ❌ Fat controller with business logic
class OrdersController < ApplicationController
  def create
    @order = Order.new(order_params)
    @order.user = current_user
    @order.total = calculate_total(@order)
    
    if @order.save
      # Send confirmation email
      OrderMailer.confirmation(@order).deliver_now
      
      # Update inventory
      @order.line_items.each do |item|
        product = item.product
        product.stock -= item.quantity
        product.save!
      end
      
      # Create invoice
      invoice = Invoice.create!(
        order: @order,
        amount: @order.total,
        due_date: 30.days.from_now
      )
      
      # Notify admin
      AdminMailer.new_order(@order).deliver_now
      
      redirect_to @order
    else
      render :new
    end
  end
  
  private
  
  def calculate_total(order)
    total = 0
    order.line_items.each do |item|
      total += item.price * item.quantity
    end
    if order.coupon_code
      total -= total * 0.1
    end
    total
  end
end
```

**Why it's bad:**
- Controller has too much responsibility
- Business logic in controller
- Hard to test
- Not reusable
- Difficult to maintain

**Better:**
```ruby
# ✅ Use service object
class OrdersController < ApplicationController
  def create
    result = OrderCreationService.new(
      current_user,
      order_params
    ).call
    
    if result.success?
      redirect_to result.order, notice: 'Order created!'
    else
      @order = result.order
      flash.now[:alert] = result.errors.join(', ')
      render :new
    end
  end
end

# app/services/order_creation_service.rb
class OrderCreationService
  def initialize(user, order_params)
    @user = user
    @order_params = order_params
  end
  
  def call
    ActiveRecord::Base.transaction do
      create_order
      update_inventory
      send_notifications
      Result.success(@order)
    end
  rescue => e
    Result.failure(@order, [e.message])
  end
  
  # ... private methods
end
```

---

### 3. Ignoring Ruby Conventions

**Bad:**
```ruby
# ❌ Not following Ruby conventions
class user  # Class name should be capitalized
  def GetUserName()  # Use snake_case, not PascalCase
    return @userName  # Use snake_case for variables
  end
  
  def set_user_name(name)
    @userName = name  # Inconsistent naming
  end
end

# ❌ Not using Ruby idioms
def get_active_users
  result = []
  users = User.all
  for i in 0...users.length do  # Don't use C-style loops
    if users[i].active == true  # Don't compare booleans
      result.push(users[i])  # Use << or better, use select
    end
  end
  return result  # Unnecessary return
end

# ❌ Monkeypatching core classes unsafely
class String
  def blank?  # This already exists in Rails!
    self == ''
  end
end
```

**Why it's bad:**
- Violates Ruby naming conventions
- Not idiomatic Ruby
- Unsafe monkeypatching
- Hard to read

**Better:**
```ruby
# ✅ Follow Ruby conventions
class User
  def user_name
    @user_name
  end
  
  def user_name=(name)
    @user_name = name
  end
  
  # Or use attr_accessor
  attr_accessor :user_name
end

# ✅ Use Ruby idioms
def active_users
  User.where(active: true)
  # or
  User.all.select(&:active?)
end

# ✅ Safe refinements
module StringExtensions
  refine String do
    def fancy_method
      # Custom behavior
    end
  end
end

# Use in specific scope
using StringExtensions
```

---

### 4. Ignoring Errors and Exceptions

**Bad:**
```ruby
# ❌ Rescuing everything
def process_payment
  # ... payment logic
rescue => e
  # Silent failure
end

# ❌ Using exceptions for flow control
def find_user
  User.find(params[:id])
rescue ActiveRecord::RecordNotFound
  User.create!(email: params[:email])
end

# ❌ Not handling specific exceptions
def api_call
  HTTParty.get('https://api.example.com/data')
rescue
  nil
end
```

**Why it's bad:**
- Silent failures
- Using exceptions for control flow
- Catching too broad exceptions
- No logging

**Better:**
```ruby
# ✅ Handle specific exceptions
def process_payment
  PaymentGateway.charge(amount)
rescue PaymentGateway::CardDeclined => e
  flash[:error] = 'Card was declined'
  Rails.logger.error("Payment declined: #{e.message}")
  false
rescue PaymentGateway::NetworkError => e
  flash[:error] = 'Network error, please try again'
  Rails.logger.error("Network error: #{e.message}")
  false
end

# ✅ Use proper conditionals
def find_or_create_user
  User.find_by(id: params[:id]) || 
    User.create(email: params[:email])
end

# ✅ Handle specific API errors
def api_call
  HTTParty.get('https://api.example.com/data')
rescue HTTParty::Error => e
  Rails.logger.error("API call failed: #{e.message}")
  nil
rescue Timeout::Error => e
  Rails.logger.error("API timeout: #{e.message}")
  nil
end
```

---

### 5. Missing Database Indexes

**Bad:**
```ruby
# ❌ Migration without indexes
class CreateUsers < ActiveRecord::Migration[7.0]
  def change
    create_table :users do |t|
      t.string :email      # Frequently queried, needs index!
      t.string :username   # Frequently queried, needs index!
      t.references :organization  # foreign key without index
      
      t.timestamps
    end
  end
end

# ❌ Querying without indexes
User.where(email: 'user@example.com')  # Slow table scan
```

**Why it's bad:**
- Slow queries on large tables
- No foreign key indexes
- Database performance issues

**Better:**
```ruby
# ✅ Proper indexes
class CreateUsers < ActiveRecord::Migration[7.0]
  def change
    create_table :users do |t|
      t.string :email, null: false
      t.string :username
      t.references :organization, foreign_key: true, index: true
      
      t.timestamps
    end
    
    add_index :users, :email, unique: true
    add_index :users, :username, unique: true
  end
end
```

---

## 📋 Best Practices

### Rails Conventions
- **Follow MVC pattern** strictly
- **Use RESTful routes** whenever possible
- **Strong parameters** for security
- **Before actions** for DRY controllers
- **Service objects** for complex business logic

### Active Record
- **Eager loading** to avoid N+1 queries
- **Database indexes** on frequently queried columns
- **Validations** at model level
- **Scopes** for reusable queries
- **Transactions** for data integrity

### Code Style
- **Ruby naming conventions** (snake_case, PascalCase)
- **Use blocks and iterators** idiomatically
- **Safe navigation** operator (&.)
- **Symbol to proc** for clarity
- **Guard clauses** over nested conditionals

### Testing
- **RSpec** for behavior-driven development
- **Factory Bot** for test data
- **Test coverage** for critical paths
- **Request specs** for integration tests
- **Model specs** for business logic

### Performance
- **Pagination** for large datasets
- **Background jobs** for long-running tasks
- **Caching** for expensive operations
- **Database connection pooling**
- **Asset pipeline** optimization

---

## 🔍 Analysis Rules

### Code Quality Checks

1. **Security**
   - Check for: SQL injection vulnerabilities
   - Look for: Parameterized queries
   - Validate: Strong parameters usage

2. **Performance**
   - Check for: N+1 queries
   - Look for: Eager loading (includes, preload)
   - Validate: Database indexes

3. **Architecture**
   - Check for: Fat controllers/models
   - Look for: Service objects
   - Validate: Single Responsibility Principle

4. **Conventions**
   - Check for: Naming conventions
   - Look for: RESTful routes
   - Validate: Rails best practices

5. **Testing**
   - Check for: Test coverage
   - Look for: Proper test structure
   - Validate: Edge cases tested

---

## 📊 Example Analysis

### Before (Poor Code)
```ruby
# Many issues
class UsersController < ApplicationController
  def index
    @users = User.all
    @users.each do |user|
      user.posts.count
    end
  end
  
  def search
    @users = User.where("name LIKE '%#{params[:query]}%'")
  end
  
  def create
    user = User.new
    user.email = params[:email]
    user.name = params[:name]
    user.save
    redirect_to user
  end
end
```

**Issues:**
- Loads all users (memory issue)
- N+1 query problem
- SQL injection vulnerability
- No strong parameters
- No error handling
- No validation checks

### After (Good Code)
```ruby
# Clean, safe, performant
class UsersController < ApplicationController
  def index
    @users = User.includes(:posts)
                 .page(params[:page])
                 .per(50)
  end
  
  def search
    @users = User.where('name LIKE ?', "%#{params[:query]}%")
                 .page(params[:page])
  end
  
  def create
    @user = User.new(user_params)
    
    if @user.save
      redirect_to @user, notice: 'User created!'
    else
      render :new, status: :unprocessable_entity
    end
  end
  
  private
  
  def user_params
    params.require(:user).permit(:email, :name)
  end
end
```

**Improvements:**
- Pagination for memory efficiency
- Eager loading to prevent N+1
- Parameterized query for security
- Strong parameters
- Error handling
- Proper status codes

---

## 🚀 Quick Commands

```bash
# Create new Rails app
rails new myapp --database=postgresql

# Generate scaffold
rails generate scaffold Article title:string body:text

# Database
rails db:create
rails db:migrate
rails db:seed

# Console
rails console

# Server
rails server

# Tests
bundle exec rspec

# Bundler
bundle install
bundle update

# Rake tasks
rake -T
rake db:migrate
```

---

## 📚 Recommended Resources

- **Ruby on Rails Guides**: https://guides.rubyonrails.org/
- **RubyGems**: https://rubygems.org/
- **RSpec**: https://rspec.info/
- **Ruby Style Guide**: https://rubystyle.guide/
- **Rails API Docs**: https://api.rubyonrails.org/

---

**Generated with AGOY Agent v2.3.0**
