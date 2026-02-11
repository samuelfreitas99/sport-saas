# Arquitetura do Produto

## Visão do Produto

O produto é uma plataforma multi-tenant que permite diferentes tipos de organizações (player, casual_group, sports_center) com planos definidos. Cada tipo de organização tem experiências totalmente separadas.

## Módulos

1. **Auth**: Gerenciamento de autenticação e autorização.
2. **Organizations**: Gerenciamento de organizações e membros.
3. **Sports Center**: Gerenciamento de locais esportivos, quadras, mídia, regras de preços e políticas.
4. **Reservations**: Gerenciamento de reservas, blocos e pacotes.
5. **Casual Group**: Gerenciamento de grupos casual, jogos, presença, convites e mensagens.
6. **Marketplace**: Gerenciamento de listagens públicas e filtros de busca.
7. **Audit**: Auditoria e logs.

## Stack Escolhida

- **Backend**: FastAPI
- **Banco de Dados**: PostgreSQL
- **Cache**: Redis
- **Frontend**: Next.js

## Realtime

O sistema suporta comunicação em tempo real através do WebSocket.

## Jobs

Tarefas periódicas serão gerenciadas usando Celery.

## Logs/Audit

Todos os logs e auditoria são armazenados no banco de dados PostgreSQL.

## Marketplace

O marketplace permite a listagem de quadras, detalhes de quadra e filtros de busca.
