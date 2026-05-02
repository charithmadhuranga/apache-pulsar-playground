import requests
import time

ADMIN_URL = "http://localhost:8080/admin/v2"

def setup_cluster():
    # 1. Create Tenant
    tenant_url = f"{ADMIN_URL}/tenants/my-tenant"
    tenant_data = {"adminRoles": [], "allowedClusters": ["standalone"]}
    requests.put(tenant_url, json=tenant_data)

    # 2. Create Namespace
    ns_url = f"{ADMIN_URL}/namespaces/my-tenant/my-namespace"
    requests.put(ns_url)

    # 3. Create Partitioned Topic (3 partitions)
    topic_url = f"{ADMIN_URL}/persistent/my-tenant/my-namespace/test-topic/partitions"
    requests.put(topic_url, data="3")

    print("Namespace created: my-tenant/my-namespace")
    print("Topic created: persistent://my-tenant/my-namespace/test-topic")

if __name__ == "__main__":
    setup_cluster()