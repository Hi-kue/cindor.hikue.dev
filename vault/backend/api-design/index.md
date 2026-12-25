---
title: Introduction to API Design
date: Thursday 26th November 2026 8:40:00
modified_date: Thursday 26th November 2026 8:40:00
summary: Introduction to API Design fundamentals and understanding concepts like REST, GraphQL, networking, pagination, auth, security and much more.
aliases: api-design
uuid: 176520e3-3b60-41c1-9551-c8a7f7b7b47b
tags:
    - index
    - cindor
    - cindor-docs
    - api-design
    - api-design-roadmap
index_depth: 0
hidden: false
is_index?: true
hide:
    - navigation
    - toc
---

# Introduction to API Design

## Summary

This page serves as the main index file for API Design. Application Programming
Interfaces (APIs) provide a standardized interface through which applications,
services, and software components communicate with one another.

API Design is the process of defining how these systems communicate, exchange
information, expose functionality, and manage resources in a predictable,
secure, reliable, and maintainable manner.

A well-designed API is not simply a collection of endpoints that expose backend
functionality, but rather a contract between a service and its consumers.
There are several key principles that guide effective API Design, which include
the following:

- Consistency;
- Usability;
- Reliability;
- Security;
- Performance;
- Scalability;
- Maintainability;
- Backward Compatibility.

Throughout this section, we will primarily focus on Representational State
Transfer (REST) as an architectural style for designing APIs. REST itself
consists of 6 architectural constraints, which are the following:

- Client-Server Architecture;
- Statelessness;
- Cacheability;
- Uniform Interface;
- Layered System;
- Code on Demand (Optional).

Alongside REST, we will also explore alternative approaches to API Design,
such as GraphQL and gRPC, and understand the architectural trade-offs
associated with each approach.

## Purpose & Scope

For this entire folder `/api-design`, we will be looking into the fundamentals
of API Design, from how clients and servers communicate at the networking level,
to the principles, architectural patterns, and security practices that govern
how we design and develop production-grade APIs.

The scope of this folder includes but is not limited to the following:

- **Networking Fundamentals**: This includes the foundational networking
  concepts that allow clients and servers to communicate with one another.
    - Client-Server Architecture;
    - DNS;
    - TCP/IP;
    - SSL/TLS;
    - HTTP/HTTPS;
    - HTTP Request-Response Lifecycle;
    - HTTP/1.1, HTTP/2, and HTTP/3;
    - Connection Establishment and Reuse.

- **HTTP Fundamentals**: This includes the fundamentals of the HTTP protocol
  and understanding the semantics behind requests and responses.
    - HTTP Methods (GET, POST, PUT, PATCH, DELETE, HEAD, OPTIONS);
    - HTTP Status Codes (1xx, 2xx, 3xx, 4xx, 5xx);
    - HTTP Headers;
    - Request and Response Bodies;
    - Query and Path Parameters;
    - Content Types and Content Negotiation;
    - Safe and Idempotent HTTP Methods;
    - PUT vs PATCH.

- **REST API Design**: This includes the principles and architectural
  constraints of REST, alongside practices for designing resource-oriented
  APIs that are consistent and maintainable.
    - REST Architectural Constraints;
    - Resource Identification and Modelling;
    - Resource Representations;
    - URI Design;
    - Endpoint Naming Conventions;
    - Collections and Individual Resources;
    - Nested Resources and Resource Relationships;
    - Request and Response Design;
    - Standardized Error Responses;
    - HATEOAS.

- **Data Retrieval & Management**: This includes the different techniques
  used to retrieve, organize, modify, and transfer data through APIs.
    - Offset-Based Pagination;
    - Cursor-Based Pagination;
    - Pagination Metadata;
    - Filtering;
    - Sorting;
    - Searching;
    - Field Selection;
    - File Uploads and Downloads;
    - Multipart Requests;
    - Presigned URLs.

- **Caching & Reliability**: This includes the patterns and mechanisms used
  to improve API performance, prevent duplicate operations, and ensure
  predictable behaviour during failures and concurrent requests.
    - HTTP Caching;
    - Cache-Control Headers;
    - Entity Tags (ETags);
    - Conditional Requests;
    - If-None-Match and 304 Not Modified;
    - If-Match and 412 Precondition Failed;
    - Idempotency Keys;
    - Request Retries;
    - Exponential Backoff and Jitter;
    - Request Timeouts;
    - Optimistic Concurrency Control;
    - Lost Update Prevention.
    - More advanced reliability patterns and distributed caching concepts
      will be covered further in the folder `/system-design`.

- **API Architecture**: This includes the architectural patterns and
  practices used to structure backend applications that expose APIs,
  alongside the separation of responsibilities between application
  components.
    - Separation of Concerns;
    - Layered Architecture;
    - Controller Layer;
    - Service Layer;
    - Repository Layer;
    - Data Transfer Objects (DTOs);
    - Domain Models;
    - Dependency Injection;
    - Middleware;
    - Centralized Error Handling;
    - Webhooks;
    - Webhook Signature Verification;
    - Webhook Retries and Duplicate Event Handling.

- **Authentication & Authorization**: This includes the mechanisms used
  to establish the identity of API consumers and determine which resources
  and operations they are permitted to access.
    - Authentication vs Authorization;
    - API Keys;
    - Session-Based Authentication;
    - Cookie-Based Authentication;
    - Token-Based Authentication;
    - JSON Web Tokens (JWT);
    - Access and Refresh Tokens;
    - Token Expiration, Rotation, and Revocation;
    - OAuth 2.0;
    - Authorization Code Flow with PKCE;
    - Client Credentials Flow;
    - OpenID Connect (OIDC);
    - Role-Based Access Control (RBAC);
    - Attribute-Based Access Control (ABAC);
    - Resource Ownership and Permission Checks.

- **API Security**: This includes common API vulnerabilities, security
  risks, and the practices used to protect APIs from unauthorized access,
  malicious requests, and resource abuse.
    - OWASP API Security Top 10;
    - Broken Object Level Authorization (BOLA);
    - Broken Function Level Authorization (BFLA);
    - Broken Authentication;
    - Rate Limiting and Throttling;
    - Cross-Origin Resource Sharing (CORS);
    - Cross-Site Request Forgery (CSRF);
    - SQL Injection;
    - Input Validation and Sanitization;
    - Mass Assignment Vulnerabilities;
    - Sensitive Data Exposure;
    - Credentials and Secrets Management;
    - Transport Encryption.

- **API Lifecycle & Documentation**: This includes the practices and
  technologies used to document, maintain, version, and evolve APIs
  throughout their operational lifetime without unnecessarily breaking
  existing consumers.
    - API Contracts;
    - API-First Design;
    - Contract-First vs Code-First Development;
    - OpenAPI Specification;
    - Swagger;
    - API Versioning Strategies;
    - URI-Based Versioning;
    - Header-Based Versioning;
    - Query Parameter Versioning;
    - Media Type Versioning;
    - Backward Compatibility;
    - Breaking and Non-Breaking Changes;
    - API Deprecation;
    - Deprecation and Sunset Headers;
    - API Migration Strategies;
    - Contract Testing.

- **API Paradigms & Protocols**: This includes the different approaches
  to designing APIs and communication interfaces, alongside understanding
  their advantages, disadvantages, and architectural trade-offs.
    - REST;
    - GraphQL;
    - GraphQL Schemas, Queries, and Mutations;
    - GraphQL Resolvers;
    - Over-fetching and Under-fetching;
    - N+1 Query Problem;
    - Remote Procedure Calls (RPC);
    - gRPC;
    - Protocol Buffers;
    - Unary and Streaming Communication;
    - REST vs GraphQL vs gRPC.

## Folder Structure

The `/api-design` folder is organized into sub-folders that go over each
concept in depth, along with some folders going deeper into specific
architectural patterns, technologies, and practical implementations.
Here is a high level overview of the folder structure:

```bash
api-design/
├── index.md                    # You are here!
├── changelog.md                # Changelog index file for all topics
├── networking/
│   ├── dns/
│   ├── tcp-ip/
│   ├── tls/
│   ├── http-https/
│   ├── request-lifecycle/
│   └── http-versions/
├── http/
│   ├── methods/
│   ├── status-codes/
│   ├── headers/
│   ├── requests-responses/
│   ├── content-negotiation/
│   └── method-semantics/
├── rest/
│   ├── constraints/
│   ├── resources/
│   ├── uri-design/
│   ├── naming-conventions/
│   ├── resource-relationships/
│   ├── response-design/
│   ├── error-handling/
│   └── hateoas/
├── data-management/
│   ├── pagination/
│   ├── filtering/
│   ├── sorting/
│   ├── searching/
│   ├── field-selection/
│   └── file-uploads/
├── reliability/
│   ├── caching/
│   ├── etags/
│   ├── conditional-requests/
│   ├── idempotency/
│   ├── retries/
│   ├── timeouts/
│   └── concurrency-control/
├── architecture/
│   ├── layered-architecture/
│   ├── controllers/
│   ├── services/
│   ├── repositories/
│   ├── dtos/
│   ├── dependency-injection/
│   ├── middleware/
│   └── webhooks/
├── authentication/
│   ├── api-keys/
│   ├── sessions/
│   ├── jwt/
│   ├── access-refresh-tokens/
│   ├── oauth2/
│   └── oidc/
├── authorization/
│   ├── rbac/
│   ├── abac/
│   └── resource-ownership/
├── security/
│   ├── owasp/
│   ├── bola/
│   ├── bfla/
│   ├── rate-limiting/
│   ├── cors/
│   ├── csrf/
│   ├── sql-injection/
│   └── input-validation/
├── lifecycle/
│   ├── api-contracts/
│   ├── versioning/
│   ├── backward-compatibility/
│   ├── deprecation/
│   ├── sunset/
│   ├── openapi/
│   ├── swagger/
│   └── contract-testing/
├── paradigms/
│   ├── rest/
│   ├── graphql/
│   ├── grpc/
│   └── comparison/
├── projects/
│   └── photo-sharing-api/
└── */...
```

Each topic within the respective sub-folders will follow the standard
documentation structure:

```bash
<topic>/
├── index.md                    # Topic overview/details, root
└── changelogs/
    └── YYYY-MM-DD-changelog-<shortform>.md
```

Things that I need to take note of:

- HTTP/HTTPS;
- REST;
- GraphQL;
- gRPC;
- Protocol Buffers;
- OpenAPI;
- Swagger;
- OAuth 2.0;
- OpenID Connect;
- JSON Web Tokens (JWT);
- OWASP API Security Top 10;
- FastAPI;
- Pydantic;
- SQLAlchemy;
- PostgreSQL;
- Redis;
- S3-Compatible Object Storage;
- cURL;
- HTTPie;
- Bruno or Postman;
- Wireshark;
- Pytest;
- k6.

Before moving towards the more complex concepts of API Design, we need to
first understand how communication between clients and servers occurs.
This includes understanding DNS, TCP/IP, TLS, and the HTTP protocol itself.

I already have experience with Python and developing backend applications,
alongside some familiarity with Go. These 2 languages should be more than
enough to learn and practically implement the various concepts associated
with API Design.

Python and FastAPI will primarily be used for practical implementations,
while Go can be used as an alternative language when exploring lower-level
HTTP implementations and communication protocols such as gRPC.

After understanding the networking and HTTP fundamentals, we would need to
move towards understanding REST as an architectural style, how resources
should be modelled, and how endpoints should be designed around these
resources rather than arbitrary actions.

Once these foundational concepts are understood, we can move towards more
advanced topics such as pagination, caching, idempotency, concurrency
control, authentication, authorization, and API Security.

Finally, we would need to understand how APIs are maintained throughout
their operational lifetime, including documentation, versioning, backward
compatibility, deprecation, and migration strategies, before exploring
alternative approaches such as GraphQL and gRPC.

The flow is mapped out as follows:

```bash
Learn Networking Fundamentals
    -> DNS, TCP/IP, SSL/TLS, HTTP, HTTPS
    -> Client-Server Architecture
    -> Request-Response Lifecycle
|
Learn HTTP Fundamentals
    -> HTTP Methods, Status Codes, Headers
    -> Request and Response Anatomy
    -> Content Negotiation
    -> Safe and Idempotent Methods
    -> PUT vs PATCH
|
Learn REST API Design
    -> REST Architectural Constraints
    -> Resource Modelling and Representations
    -> URI Design and Naming Conventions
    -> Resource Relationships
    -> Response Design and Error Handling
    -> HATEOAS
|
Learn Data Retrieval & Management
    -> Offset and Cursor Pagination
    -> Filtering, Sorting, Searching
    -> Field Selection
    -> File Uploads, Multipart Requests, Presigned URLs
|
Learn Caching & Reliability
    -> HTTP Caching and Cache-Control
    -> ETags, If-None-Match, 304 Not Modified
    -> If-Match and Optimistic Concurrency Control
    -> Idempotency Keys
    -> Retries, Backoff, Jitter, Timeouts
|
Learn API Architecture
    -> Controller, Service, Repository Layers
    -> DTOs and Domain Models
    -> Dependency Injection and Middleware
    -> Centralized Error Handling
    -> Webhooks and Reliable Event Delivery
|
Learn Authentication
    -> API Keys
    -> Sessions and Cookies
    -> JSON Web Tokens (JWT)
    -> Access and Refresh Tokens
    -> OAuth 2.0
    -> OpenID Connect
|
Learn Authorization
    -> Role-Based Access Control (RBAC)
    -> Attribute-Based Access Control (ABAC)
    -> Resource Ownership
    -> Resource-Level Permission Checks
|
Learn API Security
    -> OWASP API Security Top 10
    -> BOLA, BFLA, Broken Authentication
    -> Rate Limiting and Throttling
    -> CORS, CSRF, SQL Injection
    -> Input Validation and Secrets Management
|
Learn API Lifecycle & Documentation
    -> API Contracts
    -> OpenAPI and Swagger
    -> API Versioning Strategies
    -> Backward Compatibility
    -> Deprecation and Sunset
    -> Migration Strategies and Contract Testing
|
Learn Alternative API Paradigms & Protocols
    -> GraphQL, Schemas, Queries, Mutations, Resolvers
    -> RPC, gRPC, Protocol Buffers
    -> Unary and Streaming Communication
    -> REST vs GraphQL vs gRPC
    -> Architectural Trade-offs
```

## Practical Learning

Throughout this folder, we will be developing a photo-sharing application
API that will serve as the primary practical implementation for the various
concepts covered throughout the learning roadmap.

The purpose of developing a single application throughout the roadmap is
to understand how these concepts interact with one another within a
realistic application, rather than developing isolated implementations
that do not provide a complete understanding of API Design.

The application will consist of the following primary resources:

- Users;
- Profiles;
- Posts;
- Photos;
- Comments;
- Likes;
- Followers;
- Feeds;
- Sessions;
- Notifications.

The application will be incrementally developed through the following
practical projects and milestones:

- **HTTP Request Inspector**: Understand how HTTP requests and responses
  are constructed, transmitted, and processed between clients and servers.

- **HTTP Playground API**: Create a basic API to experiment with HTTP
  methods, status codes, headers, and request-response semantics.

- **Photo Sharing REST API**: Design and implement a resource-oriented
  REST API that provides CRUD operations for users, posts, comments,
  likes, and followers.

- **Paginated Feed & File Upload API**: Implement offset and cursor-based
  pagination, filtering, sorting, searching, and file upload mechanisms.

- **Reliable API Operations**: Implement HTTP caching, ETags, conditional
  requests, idempotency keys, retries, and optimistic concurrency control.

- **Layered API Architecture**: Refactor the application into controller,
  service, and repository layers, alongside implementing middleware,
  dependency injection, and centralized error handling.

- **Webhook Delivery System**: Implement a webhook system that supports
  event notifications, signature verification, retries, and duplicate
  event handling.

- **Authentication & Authorization System**: Implement and compare
  authentication mechanisms, alongside access control models and
  resource-level permission checks.

- **API Security Hardening**: Identify and address common API
  vulnerabilities through security testing, rate limiting, input
  validation, and appropriate access controls.

- **API Versioning & Documentation**: Document the API using OpenAPI
  and Swagger, introduce API versioning, and experiment with backward
  compatibility, deprecation, and migration strategies.

- **REST, GraphQL & gRPC Comparison**: Implement equivalent functionality
  using REST, GraphQL, and gRPC to understand the differences, advantages,
  disadvantages, and appropriate use cases of each approach.

!!! note

    Authentication, authorization, security, validation, and documentation
    should be incorporated from the beginning of the application.

    Although these concepts will be studied in greater depth during their
    respective sections, they should not be treated as features that are
    only implemented towards the end of application development.

## Recommended Sub-Topics/Sections

!!! info

    We recommend looking at the foundational notes first, before moving on
    to the more complex topics that are often deep dives into specific
    architectural patterns, security mechanisms, and technologies used
    within API Design!

While you are free to explore sections of the folder `/api-design`, here
are a few picked notes and documents that provide a good introduction
to getting started:

- [Networking Fundamentals](networking/index.md): This note covers the
  foundational networking concepts, such as DNS, TCP/IP, TLS, HTTP,
  and the request-response lifecycle.

- [HTTP Fundamentals](http/index.md): This note covers HTTP methods,
  status codes, headers, request and response structures, and the
  semantics behind HTTP communication.

- [REST API Design](rest/index.md): This note covers the architectural
  constraints of REST, resource modelling, URI design, naming conventions,
  and resource relationships.

- [Data Retrieval & Management](data-management/index.md): This note
  covers pagination, filtering, sorting, searching, and file uploads.

- [Caching & Reliability](reliability/index.md): This note covers HTTP
  caching, ETags, conditional requests, idempotency keys, retries,
  and concurrency control.

- [API Architecture](architecture/index.md): This note covers layered
  architecture, controllers, services, repositories, dependency
  injection, middleware, and webhooks.

- [Authentication](authentication/index.md): This note covers API keys,
  sessions, JWTs, access and refresh tokens, OAuth 2.0, and OpenID Connect.

- [Authorization](authorization/index.md): This note covers RBAC, ABAC,
  resource ownership, and resource-level permission checks.

- [API Security](security/index.md): This note covers common API
  vulnerabilities, OWASP API Security, BOLA, rate limiting, CORS,
  CSRF, and SQL injection.

- [API Lifecycle & Documentation](lifecycle/index.md): This note covers
  API contracts, OpenAPI, Swagger, versioning, backward compatibility,
  deprecation, and sunset strategies.

- [API Paradigms & Protocols](paradigms/index.md): This note covers
  REST, GraphQL, gRPC, and the architectural trade-offs associated
  with each approach.

- [Practical Learning Projects](projects/index.md): This section
  contains the practical implementations and projects associated
  with the various concepts covered throughout the learning roadmap.
