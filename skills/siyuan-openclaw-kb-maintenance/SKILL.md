---
name: siyuan-openclaw-kb-maintenance
description: Use when OpenClaw needs to maintain a SiYuan knowledge base with the official CLI, MCP, or documented API, especially for read-after-write verification and safe recovery from partial or uncertain results.
---

# SiYuan OpenClaw KB Maintenance

Use official SiYuan interfaces. The verification baseline was SiYuan v3.8.10 on Linux x64. Check the installed version before relying on version-specific commands.

## Choose the interface

**Local workspace.** The CLI accesses data directly without an HTTP server. Use `siyuan` or the packaged `resources/kernel/SiYuan-Kernel` with its resources. Pass a local path to `-w`. Avoid concurrent writers. If the application or server is using the workspace, use its supported remote interface or arrange a safe maintenance window. Encrypted notebooks require the in-app workflow in v3.8.10.

Read-only examples (replace the workspace, keyword and document ID):

```bash
siyuan --version
siyuan --help
siyuan notebook list -w /absolute/path/to/workspace -f json
siyuan search "keyword" -w /absolute/path/to/workspace -f json
siyuan block kramdown --id DOCUMENT_ID -w /absolute/path/to/workspace -f json
```

Check the specific command's `--help` before writing. Prefer supported file or stdin input for long or literal Markdown. Preserve literal `\n` sequences.

**Running or remote instance.** For v3.8.10, use the instance's `/mcp` endpoint over Streamable HTTP when supported. Confirm instance and authentication, then list allowed tools before writing. Otherwise use the documented HTTP API for that version with an authorized token from secure storage. Check both HTTP status and API result. Local anonymous access does not imply remote access.

A server-side import path must exist on the server. For a client-side file, upload it through a supported interface and verify the resulting asset reference.

## Change and verify

1. Confirm the authorized scope, workspace or instance, notebook and document IDs. Read the affected content and specify the intended change. For destructive or broad edits, establish recovery and obtain required approval. Use a documented dry run if available and distinguish it from an actual write.
2. Execute once. Keep the original IDs, returned IDs, operation status and errors for recovery.
3. Even after exit status 0 or API `code=0`, read back by ID where possible. If indexing lags, retry only the read within a bounded window. Mark inconclusive results unverified.
   - For creation, check that the returned ID exists in the intended notebook and location. For a move or rename, verify the same ID at the new path or title.
   - For content edits, compare the affected blocks and surrounding content. For deletion, verify the intended object is absent and unrelated objects remain.
   - For assets, templates or exports, check the reference or artifact is accessible. A server path alone cannot confirm a download.
4. On partial failure, preserve completed work. After a timeout or lost response, inspect the current state before retrying. Never blindly repeat creation or destructive operations.

Test writes only in a disposable workspace. For persistence tests, restart only that test instance and read back the same IDs. Remove only authorized test artifacts and verify cleanup.

Report expected and observed changes, verified and partial results, unknown or untested outcomes, IDs needed for recovery, the next safe step and cleanup status. Log only necessary metadata such as interface, IDs, counts or hashes, elapsed time and verification status. Never expose credentials, full configuration, unrelated notes or unbounded tool output.

## Official references

- [Download SiYuan](https://b3log.org/siyuan/download.html)
- [Official CLI guide, v3.8.10](https://github.com/siyuan-note/siyuan/blob/v3.8.10/README.zh-CN.md#%EF%B8%8F-命令行接口)
- [Current CLI guide](https://github.com/siyuan-note/siyuan/blob/master/README.zh-CN.md#%EF%B8%8F-命令行接口)
- [Documented HTTP API, v3.8.10](https://github.com/siyuan-note/siyuan/blob/v3.8.10/docs/API.zh-CN.md)
- [Official MCP server implementation, v3.8.10](https://github.com/siyuan-note/siyuan/blob/v3.8.10/kernel/mcp/server.go)

Keep command details in the official documentation. Do not maintain a parallel CLI wrapper or command registry.
