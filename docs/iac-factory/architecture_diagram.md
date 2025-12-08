```mermaid
C4Container
  title Container diagram for Sample Web App

  Boundary(boundary_application, "Application Domain") {
    Container(auth_service, "auth-service", "Node.js", "Container in Application domain")
    Container(products_service, "products-service", "Python", "Container in Application domain")
  }

  Boundary(boundary_data, "Data Domain") {
    ContainerDb(user_db, "user-db", "PostgreSQL", "Database in Data domain")
    ContainerDb(session_cache, "session-cache", "Redis", "Cache in Data domain")
  }

  Boundary(boundary_public, "Public Domain") {
    Container(api_gateway, "api-gateway", "AWS API Gateway", "Gateway in Public domain")
  }

  Boundary(boundary_web, "Web Domain") {
    Container(web_frontend, "web-frontend", "React", "Container in Web domain")
  }

  Rel(web_frontend, api_gateway, "Makes API calls", "HTTPS")
  Rel(api_gateway, auth_service, "Routes auth requests", "HTTP")
  Rel(api_gateway, products_service, "Routes product requests", "HTTP")
  Rel(auth_service, user_db, "Reads/writes user data", "SQL")
  Rel(auth_service, session_cache, "Stores session tokens", "TCP")
  Rel(products_service, user_db, "Reads product data", "SQL")
```
