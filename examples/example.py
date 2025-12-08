'''
Example usage of the iac-factory package.

This script demonstrates how to define a sample infrastructure for a web application,
including a public-facing gateway, a web frontend, multiple backend services,
a database, and a cache. It then generates the corresponding Pulumi code and
a Mermaid C4 architecture diagram.
'''

from iac_factory import IacFactory, Gateway, Container, Rdms, Cache

def main():
    '''Main function to run the example'''
    # 1. Initialize the factory
    factory = IacFactory(name="Sample Web App")

    # 2. Define infrastructure components
    print("Defining components...")
    # Public-facing components
    api_gateway = Gateway("api-gateway", domain_type="Public", technology="AWS API Gateway")

    # Web-tier components
    web_frontend = Container("web-frontend", domain_type="Web", technology="Juris.js")

    # Application-tier components
    auth_service = Container("auth-service", domain_type="Application", technology="Node.js")
    products_service = Container("products-service", domain_type="Application", technology="Python")

    # Data-tier components
    user_database = Rdms("user-db", domain_type="Data", technology="PostgreSQL")
    session_cache = Cache("session-cache", domain_type="Data", technology="Redis")

    # 3. Add components to the factory
    factory.add_component(api_gateway)
    factory.add_component(web_frontend)
    factory.add_component(auth_service)
    factory.add_component(products_service)
    factory.add_component(user_database)
    factory.add_component(session_cache)

    # 4. Define connections between components
    print("Defining connections...")
    # User-facing connections
    factory.add_connection(web_frontend, api_gateway, "Makes API calls", "HTTPS")

    # Gateway to backend services
    factory.add_connection(api_gateway, auth_service, "Routes auth requests", "HTTP")
    factory.add_connection(api_gateway, products_service, "Routes product requests", "HTTP")

    # Backend service to data stores
    factory.add_connection(auth_service, user_database, "Reads/writes user data", "SQL")
    factory.add_connection(auth_service, session_cache, "Stores session tokens", "TCP")
    factory.add_connection(products_service, user_database, "Reads product data", "SQL")

    # 5. Generate and save the outputs
    print("Generating outputs...")
    # Generate and save Mermaid diagram
    mermaid_diagram_path = "architecture_diagram.md"
    factory.save_mermaid_diagram(mermaid_diagram_path)
    print(f"Mermaid diagram saved to {mermaid_diagram_path}")

    # Generate and save Pulumi code
    pulumi_code_path = "infrastructure.py"
    factory.save_pulumi_code(pulumi_code_path)
    print(f"Pulumi code saved to {pulumi_code_path}")

    print("\n--- Generated Mermaid Diagram ---")
    print(factory.generate_mermaid_diagram())

    print("\n--- Generated Pulumi Code ---")
    print(factory.generate_pulumi_code())

if __name__ == "__main__":
    main()
