# Pharmacy Inventory App - Complete Workflow Diagram

```mermaid
flowchart TD
    Start([App Launch]) --> Init[Initialize ScreenUtil<br/>Load MaterialApp]
    Init --> Home[Home Screen<br/>Display 4 Menu Cards]

    Home --> |View Products| ViewProd[Products List Screen]
    Home --> |Add Product| AddProd[Add Product Screen]
    Home --> |New Transaction| Trans[Transaction Screen]
    Home --> |Transaction History| History[Transaction History Screen]

    %% View Products Flow
    ViewProd --> LoadProds[Load All Products<br/>from Database]
    LoadProds --> ShowProds{Products<br/>Exist?}
    ShowProds --> |Yes| DispList[Display Product List<br/>with Search Bar]
    ShowProds --> |No| EmptyMsg[Show 'No products found']

    DispList --> Search[User Can Search<br/>by Name/Category]
    Search --> FilterList[Filter & Display<br/>Matching Products]

    DispList --> EditBtn[User Clicks Edit]
    EditBtn --> EditScreen[Edit Product Screen]
    EditScreen --> EditForm[Modify Product Details]
    EditForm --> ValidEdit{Form<br/>Valid?}
    ValidEdit --> |No| ShowEditErr[Show Validation Error]
    ShowEditErr --> EditForm
    ValidEdit --> |Yes| UpdateDB[Update Product in DB<br/>with Timestamp]
    UpdateDB --> EditSuccess[Show Success Message]
    EditSuccess --> ReloadProds[Reload Products List]
    ReloadProds --> DispList

    DispList --> DelBtn[User Clicks Delete]
    DelBtn --> ConfirmDel{Confirm<br/>Delete?}
    ConfirmDel --> |No| DispList
    ConfirmDel --> |Yes| DeleteProd[Delete from DB]
    DeleteProd --> DelSuccess[Show Success Message]
    DelSuccess --> ReloadProds

    DispList --> RefreshBtn[User Clicks Refresh]
    RefreshBtn --> ReloadProds

    %% Add Product Flow
    AddProd --> AddForm[Display Product Form<br/>Name, Category, Qty, Price]
    AddForm --> UserInput[User Enters Details]
    UserInput --> SubmitAdd[User Clicks Save]
    SubmitAdd --> ValidAdd{Validate<br/>Input?}
    ValidAdd --> |Invalid| ShowErr[Show Error Message<br/>No negative values]
    ShowErr --> AddForm
    ValidAdd --> |Valid| CreateProd[Create Product Object<br/>with Timestamp]
    CreateProd --> InsertDB[Insert into Database]
    InsertDB --> AddCheck{Insert<br/>Success?}
    AddCheck --> |No| ShowAddErr[Show Error]
    ShowAddErr --> AddForm
    AddCheck --> |Yes| SuccessMsg[Show Success SnackBar]
    SuccessMsg --> BackHome1[Navigate Back to Home]

    %% Transaction Flow
    Trans --> LoadTransProds[Load All Products<br/>from Database]
    LoadTransProds --> TransScreen[Display Transaction Form<br/>Product Dropdown + Qty Field]
    TransScreen --> SelectProd{User Selects<br/>Product?}
    SelectProd --> |Yes| ShowStock[Display Product Details<br/>Price & Available Stock]
    ShowStock --> EnterQty[User Enters Quantity]
    EnterQty --> CalcTotal[Auto-Calculate<br/>Total Amount]
    CalcTotal --> CompleteTrans[User Clicks Complete]

    SelectProd --> |No| CompleteTrans

    CompleteTrans --> ValidTrans1{Product<br/>Selected?}
    ValidTrans1 --> |No| ErrNoProd[Show Error:<br/>Select Product]
    ErrNoProd --> TransScreen

    ValidTrans1 --> |Yes| ValidTrans2{Quantity<br/>Entered?}
    ValidTrans2 --> |No| ErrNoQty[Show Error:<br/>Enter Quantity]
    ErrNoQty --> TransScreen

    ValidTrans2 --> |Yes| ValidTrans3{Quantity > 0?}
    ValidTrans3 --> |No| ErrInvalidQty[Show Error:<br/>Invalid Quantity]
    ErrInvalidQty --> TransScreen

    ValidTrans3 --> |Yes| CheckStock{Stock<br/>Sufficient?}
    CheckStock --> |No| InsufficientDlg[Show Dialog:<br/>Insufficient Stock]
    InsufficientDlg --> TransScreen

    CheckStock --> |Yes| CreateTrans[Create Transaction Object<br/>with Timestamp]
    CreateTrans --> ProcessTrans[Process Transaction:<br/>1. Update Product Stock<br/>2. Insert Transaction Record]
    ProcessTrans --> TransResult{Transaction<br/>Success?}
    TransResult --> |No| TransFail[Show Error Message]
    TransFail --> TransScreen
    TransResult --> |Yes| UpdateRevenue[Update Global Revenue]
    UpdateRevenue --> TransSuccess[Show Success Message]
    TransSuccess --> BackHome2[Navigate Back to Home]

    %% Transaction History Flow
    History --> LoadHistory[Query Transactions<br/>JOIN with Products Table]
    LoadHistory --> ShowHistory{Transactions<br/>Exist?}
    ShowHistory --> |No| NoTransMsg[Show 'No transactions yet']
    ShowHistory --> |Yes| DispHistory[Display Transaction List<br/>Sorted by Date DESC]
    DispHistory --> ShowDetails[Show for Each:<br/>Product Name, Qty,<br/>Date/Time, Amount]

    %% Back Navigation
    EmptyMsg -.-> BackNav1[User Navigates Back]
    NoTransMsg -.-> BackNav2[User Navigates Back]
    ShowDetails -.-> BackNav3[User Navigates Back]
    BackNav1 --> Home
    BackNav2 --> Home
    BackNav3 --> Home
    BackHome1 --> Home
    BackHome2 --> Home

    %% Database Operations
    subgraph Database["SQLite Database Operations"]
        DB1[(Products Table)]
        DB2[(Transactions Table)]
    end

    style Start fill:#90EE90
    style Home fill:#87CEEB
    style SuccessMsg fill:#98FB98
    style TransSuccess fill:#98FB98
    style EditSuccess fill:#98FB98
    style DelSuccess fill:#98FB98
    style ShowErr fill:#FFB6C6
    style ErrNoProd fill:#FFB6C6
    style ErrNoQty fill:#FFB6C6
    style ErrInvalidQty fill:#FFB6C6
    style InsufficientDlg fill:#FFB6C6
    style TransFail fill:#FFB6C6
    style ShowAddErr fill:#FFB6C6
    style ShowEditErr fill:#FFB6C6
```

## Architecture Diagram

```mermaid
flowchart LR
    subgraph Presentation["Presentation Layer"]
        HS[Home Screen]
        PLS[Products List Screen]
        APS[Add Product Screen]
        EPS[Edit Product Screen]
        TS[Transaction Screen]
        THS[Transaction History Screen]
    end

    subgraph Business["Business Logic"]
        DBH[DatabaseHelper<br/>Singleton Instance]
        Models[Models:<br/>Product<br/>TransactionModel]
        Globals[Global State<br/>globals.dart]
    end

    subgraph Data["Data Layer"]
        SQLite[(SQLite Database<br/>pharmacy.db)]
        PT[Products Table]
        TT[Transactions Table]
    end

    HS --> PLS
    HS --> APS
    HS --> TS
    HS --> THS

    PLS <--> DBH
    APS --> DBH
    EPS --> DBH
    TS <--> DBH
    THS --> DBH

    PLS <--> Globals
    TS <--> Globals

    DBH <--> Models
    DBH <--> SQLite
    SQLite --- PT
    SQLite --- TT

    style Presentation fill:#E6F3FF
    style Business fill:#FFF4E6
    style Data fill:#F0FFF0
```

## Database Schema Diagram

```mermaid
erDiagram
    PRODUCTS ||--o{ TRANSACTIONS : "has many"

    PRODUCTS {
        int id PK "Auto-increment"
        string name "NOT NULL"
        int quantity "NOT NULL"
        real price "NOT NULL"
        string category "Optional"
        string last_updated "Timestamp"
    }

    TRANSACTIONS {
        int id PK "Auto-increment"
        int product_id FK "NOT NULL"
        int quantity_sold "NOT NULL"
        real total_amount "NOT NULL"
        string transaction_date "NOT NULL"
    }
```

## State Flow Diagram

```mermaid
stateDiagram-v2
    [*] --> AppInitialized
    AppInitialized --> HomeScreen

    HomeScreen --> ViewingProducts
    HomeScreen --> AddingProduct
    HomeScreen --> ProcessingTransaction
    HomeScreen --> ViewingHistory

    ViewingProducts --> Searching
    ViewingProducts --> Editing
    ViewingProducts --> Deleting

    Searching --> ViewingProducts
    Editing --> Validating
    Validating --> ViewingProducts : Success
    Validating --> Editing : Error

    Deleting --> ConfirmingDelete
    ConfirmingDelete --> ViewingProducts : Confirmed
    ConfirmingDelete --> ViewingProducts : Cancelled

    AddingProduct --> ValidatingInput
    ValidatingInput --> SavingProduct : Valid
    ValidatingInput --> AddingProduct : Invalid
    SavingProduct --> HomeScreen

    ProcessingTransaction --> SelectingProduct
    SelectingProduct --> EnteringQuantity
    EnteringQuantity --> CalculatingTotal
    CalculatingTotal --> ValidatingTransaction
    ValidatingTransaction --> CheckingStock
    CheckingStock --> CompletingTransaction : Stock OK
    CheckingStock --> ProcessingTransaction : Insufficient
    ValidatingTransaction --> ProcessingTransaction : Invalid
    CompletingTransaction --> HomeScreen

    ViewingHistory --> HomeScreen

    ViewingProducts --> HomeScreen
    AddingProduct --> HomeScreen
    ProcessingTransaction --> HomeScreen
    ViewingHistory --> HomeScreen

    HomeScreen --> [*]
```

## Data Flow Diagram

```mermaid
flowchart TB
    User([User/Clerk])

    subgraph UI["UI Layer"]
        Screens[Flutter Screens]
        Forms[Input Forms]
        Lists[Display Lists]
    end

    subgraph Logic["Logic Layer"]
        Validation[Input Validation]
        Calculation[Price Calculation]
        Stock[Stock Management]
    end

    subgraph Database["Database Layer"]
        Helper[DatabaseHelper]
        CRUD[CRUD Operations]
        DB[(SQLite DB)]
    end

    User -->|Interacts| Screens
    User -->|Enters Data| Forms
    Screens -->|Displays| Lists

    Forms -->|Submit| Validation
    Validation -->|Valid Data| Calculation
    Calculation -->|Business Rules| Stock

    Stock -->|Database Calls| Helper
    Helper -->|Execute| CRUD
    CRUD -->|Read/Write| DB

    DB -->|Return Data| CRUD
    CRUD -->|Return Results| Helper
    Helper -->|Send Data| Screens
    Screens -->|Update UI| Lists
    Lists -->|Shows Info| User

    style User fill:#FFD700
    style UI fill:#E6F3FF
    style Logic fill:#FFF4E6
    style Database fill:#F0FFF0
```
