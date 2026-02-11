# Role-Based Access Control (RBAC)

## Papéis

1. **Superadmin**: Acesso global a todos os recursos.
2. **Org Admin**: Gerenciamento de organizações e membros.
3. **Member**: Participante em reservas e grupos casual.
4. **Captain**: Liderança de grupos casual.
5. **External Customer**: Cliente externo.

## Permissões por Domínio

- `auth`: login, refresh, me
- `organizations`: list/get
- `sports_center`: locations CRUD, courts CRUD, availability endpoint
- `reservations`: create/list/cancel/admin create block
- `casual_group`: groups, games, attendance, invites, messages, draft (captains/picks/timer)
- `marketplace`: list courts, court detail, search filters

## Princípios

- **Deny-by-default**: Todas as permissões são negadas por padrão.
