# Modelo de ameaças inicial

## Ativos a proteger
- credenciais e tokens;
- inventário de dispositivos;
- arquivos de evidência;
- relatórios e trilhas de auditoria.

## Riscos
- acesso indevido ao painel;
- cadastro de dispositivo sem autorização;
- adulteração ou exclusão de evidências;
- vazamento de dados sensíveis;
- integração maliciosa ou comprometida.

## Controles obrigatórios antes de produção
- OIDC/OAuth2 + MFA;
- RBAC por função e escopo;
- TLS em todas as conexões;
- criptografia de dados sensíveis em repouso;
- logs append-only com retenção definida;
- validação de assinatura e origem de adaptadores;
- backups testados e gestão de segredos;
- revisão de privacidade e base legal aplicável.
