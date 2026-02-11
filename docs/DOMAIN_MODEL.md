# Modelo de Domínio

## Identity (Identidade)

### Users (Usuários)
- **fields**: id, username, email, password_hash, created_at, updated_at
- **indices**: unique(username), unique(email)
- **enum**: user_type (player, casual_group, sports_center)

### Sessions/Tokens (Sessões/Token)
- **fields**: id, user_id, token, expires_at
- **indices**: unique(token)

## Organizations, Memberships (Organizações, Membros)
- **Organization**: 
  - **fields**: id, name, org_type, created_at, updated_at
  - **indices**: unique(name), unique(org_type)
- **Membership**:
  - **fields**: id, organization_id, user_id, role, created_at, updated_at
  - **indices**: unique(organization_id, user_id)

## Sports Center (Locais Esportivos)
### Locations (Localizações)
- **fields**: id, organization_id, name, address, created_at, updated_at
- **indices**: unique(organization_id, name)

### Courts (Quadras)
- **fields**: id, location_id, name, type, capacity, created_at, updated_at
- **indices**: unique(location_id, name)

### Court Media (Mídia de Quadra)
- **fields**: id, court_id, media_type, url, created_at, updated_at
- **indices**: unique(court_id, media_type)

### Pricing Rules (Regras de Preço)
- **fields**: id, organization_id, type, value, created_at, updated_at
- **indices**: unique(organization_id, type)

### Policies (Políticas)
- **fields**: id, organization_id, name, description, created_at, updated_at
- **indices**: unique(organization_id, name)

## Reservations (Reservas)
### Reservations (Reservas)
- **fields**: id, organization_id, user_id, court_id, start_time, end_time, status, created_at, updated_at
- **indices**: unique(organization_id, user_id, court_id, start_time)

### Blocks (Blocos)
- **fields**: id, reservation_id, block_start_time, block_end_time, created_at, updated_at
- **indices**: unique(reservation_id, block_start_time)

### Packages (Pacotes)
- **fields**: id, organization_id, name, description, price, created_at, updated_at
- **indices**: unique(organization_id, name)

### Package Credits (Créditos de Pacote)
- **fields**: id, package_id, user_id, credits, created_at, updated_at
- **indices**: unique(package_id, user_id)

### Payments (Pagamentos)
- **fields**: id, reservation_id, payment_method, amount, status, created_at, updated_at
- **indices**: unique(reservation_id)

## Casual Group (Grupos Casual)
### Groups (Grupos)
- **fields**: id, organization_id, name, description, created_at, updated_at
- **indices**: unique(organization_id, name)

### Games (Jogos)
- **fields**: id, group_id, start_time, end_time, status, created_at, updated_at
- **indices**: unique(group_id, start_time)

### Attendance (Presença)
- **fields**: id, game_id, user_id, attendance_status, created_at, updated_at
- **indices**: unique(game_id, user_id)

### Invites (Convites)
- **fields**: id, group_id, sender_id, receiver_id, status, created_at, updated_at
- **indices**: unique(group_id, sender_id, receiver_id)

### Messages (Mensagens)
- **fields**: id, game_id, sender_id, message, created_at, updated_at
- **indices**: unique(game_id, sender_id)

### Draft (Rascunho)
- **fields**: id, group_id, captain_id, picks, timer, status, created_at, updated_at
- **indices**: unique(group_id, captain_id)

## Marketplace (Mercado)
### Public Listings (Listagens Públicas)
- **fields**: id, organization_id, title, description, price, created_at, updated_at
- **indices**: unique(organization_id, title)

### Search Filters (Filtros de Busca)
- **fields**: id, listing_id, filter_type, value, created_at, updated_at
- **indices**: unique(listing_id, filter_type)

## Audit (Auditoria)
### Audit Log (Registro de Auditoria)
- **fields**: id, user_id, action, details, timestamp
- **indices**: unique(user_id, action)
