# Tenancy

## Modelo de Tenant

O modelo de tenant é baseado em organizações (`org_id`). Cada organização tem seu próprio contexto e dados.

## Resolução do Tenant

A resolução do tenant é feita através do campo `org_id` em todas as requisições.

## Scoping Obrigatório por org_id

Todos os endpoints devem ser escopados pelo `org_id`, exceto para superadmin.

## Exceções (Superadmin)

O superadmin tem acesso a todos os tenants e pode realizar operações globais.

## Políticas e Testes

As políticas de segurança são definidas no arquivo `contracts/openapi.yaml`. Todos os endpoints devem seguir o princípio "deny-by-default".

Testes automatizados serão implementados para garantir a consistência e segurança do sistema.
