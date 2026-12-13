# Architecture and setup

~~~mermaid
flowchart LR
    Client["Web and Android operator"] --> Auth["HTTPS and OIDC gateway"]
    Auth --> Console["Maintenance console"]
    Console --> Policy["Explicit action manifest"]
    Policy --> Read["Read-only checks"]
    Policy --> Guard["Confirmed execution"]
    Guard --> Log["Result and notification record"]
~~~

1. Run the manifest validator with the synthetic example.
2. Put the service behind authenticated HTTPS. Use separate service credentials for health checks and any privileged actions.
3. Begin with read-only checks. For every write capability, specify its confirmation, target, preconditions, and rollback. Restrict execution to explicitly configured operations.
4. Configure optional notifications after the action result log is working. Keep operator inputs, credentials, and logs outside Git.

If a button is missing, check the manifest and identity's permissions. If an update is blocked, verify it is allowed for that container and that a rollback point exists. If alerts are absent, check delivery configuration and read access to the result record.

