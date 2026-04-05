# Laboratório de Segurança: Criptografia bcrypt + Quebra de Hash com John the Ripper

## Descrição

Este projeto demonstra, em ambiente controlado, como senhas são armazenadas de forma criptografada em um banco de dados SQLite utilizando o algoritmo **bcrypt**, e como hashes podem ser quebrados com a ferramenta **John the Ripper** quando as senhas utilizadas são fracas.

O objetivo é evidenciar a importância do uso de senhas fortes, mesmo quando o sistema aplica criptografia robusta.

---

## Objetivo

- Desenvolver uma aplicação web com Flask para cadastro e autenticação de usuários
- Armazenar senhas com hash bcrypt no banco de dados SQLite
- Visualizar os hashes gerados diretamente no banco
- Utilizar o John the Ripper para quebrar hashes de senhas fracas
- Demonstrar a diferença entre senhas vulneráveis e senhas seguras

---

## Ambiente do Laboratório

| Máquina   | Sistema      | Função                        |
|-----------|--------------|-------------------------------|
| Aplicação | Ubuntu       | Servidor Flask + SQLite       |
| Atacante  | Kali Linux   | Quebra de hash (John the Ripper) |

- **Virtualização:** Hyper-V
- **Rede:** Interna (mesmo switch virtual)

---

## 🌐 Topologia da Rede

```
Ubuntu (Aplicação Flask)
        |
        |  Armazena senha com bcrypt no SQLite
        v
   users.db (hash bcrypt)
        |
        |  Hash exportado para arquivo
        v
Kali Linux (John the Ripper)
        |
        |  Ataque de dicionário (rockyou.txt)
        v
   Senha descoberta
```

---

## Configuração do Cenário

### Aplicação (Estado inicial)

- Servidor Flask ativo na porta `5000`
- Endpoints disponíveis: `/register`, `/login`, `/hash/<username>`
- Senhas armazenadas com `bcrypt` (custo padrão de 12 rounds)
- Banco de dados SQLite (`users.db`) armazenando `username` e `password_hash`

---

## Demonstração

### 1. Cadastro de Usuário

Acesse a interface web e cadastre um novo usuário via `/register.html`.

A senha informada é convertida em hash bcrypt antes de ser salva no banco:

```python
hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
```

### 2. Verificação no Banco de Dados

Consultando o banco diretamente via SQLite:

```bash
sqlite3 users.db
sqlite> select * from users;
```

Resultado: hashes bcrypt armazenados no formato `$2b$12$...`

### 3. Exportação do Hash para Arquivo

O hash do usuário alvo é extraído e salvo em um arquivo de texto:

```bash
echo "$2b$12$<hash_aqui>" > hash.txt
```

### 4. Quebra do Hash com John the Ripper

Execução do ataque de dicionário utilizando a wordlist `rockyou.txt`:

```bash
john --wordlist=/home/kali/Downloads/rockyou.txt --format=bcrypt hash.txt
```

**Detalhes do ataque:**

- Algoritmo identificado: `bcrypt [Blowfish 32/64 X3]`
- Custo (iteration count): 4096
- Threads: 4 (OpenMP)
- Senha encontrada: `mariana` *(exemplo de senha fraca)*

### 5. Exibição da Senha Quebrada

```bash
john --show hash.txt
```

---

## Resultados

| Situação | Resultado |
|----------|-----------|
| Senha fraca (ex: `mariana`) | Hash quebrado com sucesso via dicionário |
| Senha forte (complexa, longa) | Resistente ao ataque de dicionário |

---

## Evidências

- Tela da aplicação Flask com cadastro e login funcionando
- Consulta SQLite exibindo os hashes `$2b$12$...` armazenados
- Execução do John the Ripper com a senha descoberta
- Comparação entre hash vulnerável e hash de senha forte

---

## Análise

- O bcrypt é um algoritmo seguro, mas **não protege senhas fracas**
- Senhas simples (sem números e caracteres especiais) estão presentes em wordlists como `rockyou.txt`
- O John the Ripper é capaz de quebrar hashes bcrypt de senhas fracas em poucos segundos
- A segurança real depende da **qualidade da senha**, não apenas do algoritmo de hash

---

## Aprendizados

- Entendimento do funcionamento do algoritmo bcrypt
- Como senhas são armazenadas com segurança em bancos de dados
- Uso do John the Ripper para auditoria de segurança de hashes
- Importância de políticas de senhas fortes nas aplicações
- Limitações da criptografia quando combinada com senhas fracas

---

## Melhorias Futuras

- Implementar validação de força de senha no front-end e back-end
- Adicionar política de bloqueio após tentativas de login inválidas
- Utilizar salting adicional e custo de bcrypt aumentado
- Implementar autenticação multifator (MFA)
- Monitorar tentativas de login com logs estruturados

---

## Stack Utilizada

- **Back-end:** Python + Flask
- **Criptografia:** bcrypt
- **Banco de dados:** SQLite
- **Ataque:** John the Ripper + wordlist rockyou.txt
- **S.O. Servidor:** Ubuntu
- **S.O. Atacante:** Kali Linux

---

## ⚠️ Aviso

Este projeto foi realizado **apenas para fins educacionais**, em ambiente controlado e isolado. Não realize testes em sistemas sem autorização prévia.
