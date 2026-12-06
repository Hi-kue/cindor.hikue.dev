# Concepts

## System Design Concepts

### Foundations

Concepts covered within this area of foundations are the following:

- Requirements Clarification
- Logical System Design
- Non-Functional Requirements
- Functional Requirements
- System Design Trade-offs
- Availability, Durability, Consistency, Cost
- Back-of-the-Envelope Capacity Planning
- How Servers Handle Many Requests
- Horizontal vs Vertical Scaling
- Monolith vs Microservices
- Repository Pattern & Other Patterns
- Extensible Data Modeling
- Cost-aware Architecture
- When Not to Add Infrastructure

### NoSQL, Partitioning, IDs

Concepts in this area will cover the following:

- NoSQL Decision Boundaries
- Document vs Key-Value Stores
- Columnar vs Wide-Column Stores
- Graph Database Decision Boundaries
- Sharding & Partitioning
- Hot Partitioning
- Consistent Hashing
- Distributed ID Generation
- UUID, ObjectId, and Snowflake
- Snowflake ID Design
- Clock Skew and ID Ordering
- Keyset Pagination
- Bloom Filters
- Hot & Cold Storage, Archival

### Storage Engines

Concepts in this area will cover the following:

- Storage Engine Design Constraints
- Storage Engine Tradeoffs
- A File-Backed Dictionary
- Custom Binary File Format
- Byte-Range Indexed Object Store
- Immutable Versioned Data Files
- Log-Structured Storage
- Bitcask Storage Engine
- LSM-Tree Storage Engine
- Memtable, WAL, SSTable
- LSM Read Path: Blook Filters & Sparse Index
- Compaction & Amplification
- Object Storage vs Database
- S3 Object Storage Architecture
- Range Partitioning vs Consistent Hashing for Storage
- Partition Manager and Maptable
- Metadata Database for Object Storage
- Append-only Stream Layer
- Durability and Replication
- End-to-End Checksums

### Analytics & Sketches

Concepts in this area will cover the following:

- Counting at Scale
- View Counting at Scale
- Impression Counting
- HyperLoglog Cardinality Estimation
- Mergeable Sketches for Analytics
- Bucketed Time-window Aggregations
- Raw Events vs Derived Analytics
- Count-min Sketch
- Top-K Heavy Hitters
- Reservoir Sampling
- T-digest Quantile Sketch
- Streaming Percentile Analytics
- Live Reactions at High Throughput

### Media, Files, CDN

Concepts in this area will cover the following:

- Direct-to-object-storage Upload
- Image CDN & Resizing
- Avatar Service
- Video Upload: Signed URLs & Multipar
- Video Transcoding Pipeline
- Adaptive Bitrate and CDN Decider
- Signed URLs, DRM, Video Security
- Live Streaming, WebRTC, Latency
- Remote File Sync Design
- Fixed-block Chunking & Content Addressing
- Blocklist Versioned File Metadata

### Service, Product & Data Design

Concepts in this area will cover the following:

- URL Shortener, One Machine
- Rate Limiting & Abuse Prevention
- URL Shortener, Distributed
- Product Listing Service
- Collaborative Editor
- Object Store (S3, GCS, etc.)
- Kafka-Style Logging & Event Streaming
- Social Feeds Service
- Nearby Search Service
- Chat & Messaging Service
- Recommendation System Service
- Payment System Service
- Search Service
- Notification System Service

### APIs, Services, Protocols

Concepts in this area will cover the following:

- API Design Contracts
- Service-to-Service Communication
- HTTP, REST, gRPC
- TCP vs UDP
- API Gateway vs Load Balancer
- Load Balancers (Nginx)
- Consistent-Hashing Load Balancing
- Event Contracts
- Retries, Timeouts, and Idempotency
- Batching
- Backpressure
- Tail Latency
- Load Shedding

### Caching & Fast Reads

Concepts in this area will cover the following:

- Caching Layers
- Distributed Cache Design
- Cache Eviction Policies
- TTL Expiration & Cache Reapers
- Cache Concurrency Control
- Cache Availability & Database Fallback

### Async Work & Streams

Concepts in this area will cover the following:

- Delegation & Async Work
- Task Queue vs Event Stream
- Event Bus for Product Events
- Queue Lag
- Distributed Task Scheduler
- Postgres SKIP LOCKED Work Queue
- DAG Workflow Orchestration
- Rule Engine & Trigger Framework
- Fanout Patterns
- Flash Sale Inventory Locking

### Realtime, Social, Feeds

Concepts in this area will cover the following:

- Realtime Database & Websockets Scaling
- Websockets vs SSE vs Long Polling
- Social Network Database Modeling
- Social Graph: Follows and FlockDB
- Feed Generation: Push, Pull, Hybrid
- Newly-Unread Indicator System
- Hashtag Extraction & Tag Scoring
- Reaction Modelling System
- Photo Tagging Coordinates
- Live Commentary

### Reliability & Operations

Concepts in this area will cover the following:

- Observability for Distributed Systems
- SLOs, SLIs, & SLI Monitoring
- Incident Response
- Deployment & Mitigation Safety
- Database Migration Safety
- Parallel Monolith Read Drain
- Backups & Restore
- Disaster Recovery
- Data Retention, Deletion, Privacy
- Security & Abuse Prevention
- Rate Limiter Placement & Keys
- Sliding Window Rate Limiter
- Token Bucket Rate Limiter
- Multi-tenant Design

### Data Modelling & SQL

Concepts in this area will cover the following:

- Relational Database Design
- Key-Value Store on SQL
- Database Indexing
- B-Trees
- Query Planning
- Database Locking & Isolation
- MVCC
- Database WAL & Recovery
- Database Ticket Servers
- Relational Database Scaling
- Online Indexing
- Schema Evolution/Migration
- Soft Delete

### Distributed Systems & Coordination

Concepts in this area will cover the following:

- Distributed System Foundations
- Consistency Models
- Replication
- CAP & PACELC
- Clocks & Ordering
- Consensus Protocols
- Leader Election
- Distributed Locks & Leases
- Redis Redlock & Fencing Tokens
- Circuit Breakers & Timeouts
- Gossip Protocols
- Metadata Service & Node Discovery
- Distributed Hash Tables

### GEO, Matching, Recs

Concepts in this area will cover the following:

- Nearby Geospatial Search
- Geohash Prefix Spatial Index
- Grid Systems: H3, S2, GeoHash
- Redis GEO Hot Path
- Geofencing: Point in Polygon
- Ray Casting Point in Polygon
- Seen Filtering: Bloom vs Exact Sets
- Matching & Recommendation Algorithms

### Engineering Case Studies

Concepts in this area will cover the following:

- Instagrams First Architecture
- Stripe's Idempotency Keys
- Discord Stores Trillions of Messages
- Amazon Dynamo, The Paper
- GitLab's Database Incident

## AI Engineering Concepts

### Embeddings & Retrieval

Concepts in this area will cover the following:

- From Data to Vector Embeddings
- Vector Embeddings & Semantic Space
- Matching Storage to Your Workload
- Vector Compression
- Compression & Quantization
- Vector Similarity Search
- Indexing Techniques for Vector Similarity Search
- Search Execution from Query to Results
- Vector Database Internals

### Retrieval Augmented Generation

Concepts in this area will cover the following:

- RAG Architecture: Ingestion, Retrieval & Generation
- Document Parsing, Chunking & Metadata
- Embedding Models & Index Selection
- Query Rewriting & Expansion
- Keyword, Semantic & Hybrid Search
- Metadata Filtering & Access Control
- Reranking & Context Selection
- Grounded Answers, Citations & Abstention
- Index Updates, Freshness & Data Quality
- Agentic RAG & Iterative Retrieval
- RAG Failure Modes & Retrieval Evaluation

### LLM Foundations

Concepts in this area will cover the following:

- What is a Large Language Model?
- How LLMs Learn & Generate Text
- LLM Text Generation
- Making a Model Useful
- Retrieval Augmented Generation
- LLM Architecture
- Tokenization
- Prompt Engineering
- Fine-tuning
- Transfer Learning

### LLM Internals

Concepts in this area will cover the following:

- Positional Embeddings
- Attention
- Transformer Architecture
- KV Cache
- What Attention Changes

### Transformer Walkthrough

Concepts in this area will cover the following:

- Masked Attention
- Multi-head Attention
- Trace Shapes Through a Transformer

### LLM Optimizations

Concepts in this area will cover the following:

- Pages Attention
- Mixture of Experts (MoE)
- Flash Attention
- Working Through KV-Cache Allocation

### Model Tradeoffs

Concepts in this area will cover the following:

- Quantization
- Sparse Attention
- Teaching Smaller Models
- Speculative Decoding
- Match Optimization to Bottleneck

### Reasoning & Inference

Concepts in this area will cover the following:

- Reasoning Models with Human Feedback Loops
- Chain of Thought
- Tool Usage in LLMs
- Tree of Thought
- Diagnose Four Reasoning Failures

### Agentic AI

Concepts in this area will cover the following:

- Workflows vs Autonomous Agents
- Agent Loop
- Context Engineering
- Building Agent Plans You Can Check
- Planning, Execution & Reflection
- Tool Selection, Calling & Result Handling
- Structured Outputs & Schema Validation
- Memory, State & Context Management
- Human-in-the-Loop Approvals
- Multi-Agent Coordination
- Retries, Timeouts, Budgets & Stop Conditions
- Agent Failure Modes & Recovery

### MCPs

Concepts in this area will cover the following:

- Model Context Protocol (MCP) Architecture
- MCP Hosts, Clients & Servers
- Tools, Resources & Prompts
- Transport, Discovery & Tool Schemas
- Authentication, Authorization & Trust Boundaries
- MCP Security & Prompt Injection
- MCP Error Handling & Interoperability

### Evals

Concepts in this area will cover the following:

- Evaluation Goals, Tasks & Success Criteria
- Evaluation Datasets, Golden Examples & Holdout Sets
- Offline, Online & Human Evaluation
- Deterministic Checks, Rubrics & LLM-as-Judge
- Judge Calibration, Bias & Agreement with Humans
- Retrieval Metrics: Recall, Precision & Ranking
- RAG Evaluation: Relevance, Groundedness & Citations
- Agent Evaluation: Outcomes, Trajectories & Tool Use
- Multi-Turn, Stateful & Environment-Based Evals
- Safety, Security & Adversarial Evals
- Latency, Cost & Reliability Metrics
- Regression Testing, Baselines & Statistical Variability
- Error Analysis, Dataset Maintenance & Continuous Evaluation

### Agents

Concepts in this area will cover the following:

- Agent Architecture: Model, Instructions, Tools & State
- Designing Tool Interfaces & Permissions
- Single-Agent vs Multi-Agent Designs
- Agentic RAG: Retrieval as a Tool
- Planning & Verifying Multi-Step Tasks
- Sandboxed Execution & Side-Effect Management
- Observability: Traces, Logs & Debugging
- Evaluating End-to-End Agent Behavior
- Deployment, Monitoring & Feedback Loops
