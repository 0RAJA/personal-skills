# 接口与注释

## 只看签名和说明，调用者能继续写吗

先问调用者拿到结果后怎么做。如果两种情况需要不同的下一步，就在返回值里保留区别。[原例 · 有效内容和扫描进度](https://github.com/0RAJA/ui-stream/blob/cba93963c04d44b94d19a6363b20b9d579c41b09/src/ui_stream/types.py#L94-L104)

`scan(after_id, limit) -> tuple[list, int | None]` 没说整数指向哪条记录。整页被过滤时，按最后一条展示记录继续会原地打转，按空列表结束又会漏数据。

```python
@dataclass(frozen=True)
class ScanPage:
    items: list[Item]
    last_scanned_id: int | None  # 最后检查过的原始记录，可能已被过滤。


def scan(after_id: int, limit: int) -> ScanPage:
    """从 after_id 之后最多检查 limit 条原始记录，返回可展示的条目。

    即使 items 为空也按 last_scanned_id 继续。只有它为 None 才读完。
    """
    ...
```

沿用项目的类型标注习惯，优先写清业务入口、跨模块数据和回调。已有分页类型能表达两者就复用。补类型时保留对外字段和序列化约定。

## 给旧接口增加一种用法

假设导入接口原来接收文件路径，文档只举了字符串的例子，实际也接受路径对象。现在要支持文件流。按“字符串走旧逻辑，其余都当流”分支，会让旧路径对象突然失效。

回看旧代码实际做了什么，找一条有代表性的旧调用或历史样本回放。按新形式需要的能力识别它，核对同时符合两种形式的值该走哪一支。若两种意图无法可靠区分，考虑单独的参数或入口。明确允许破坏兼容时，按实际使用范围更新调用和迁移说明。[原例 · 旧对象与新用法重叠](https://github.com/0RAJA/ui-stream/blob/cba93963c04d44b94d19a6363b20b9d579c41b09/tests/test_runtime_boundaries.py#L185-L212)

## 把最容易误解的后果写在附近

名称写清动作，接口说明写清承诺，局部注释解释看似多余的条件保护了什么。[原文 · 命名与注释](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-simplification/SKILL.md#L137-L145)

- **名称** 若每次查询都可能扣减额度，`can_retry()` 容易被日志多调一次。用 `retry_budget.try_consume()` 表达消耗。额度共享时，由持有者原子地检查和扣减。
- **接口说明** 让调用者知道“正常返回表示结果已保存，提醒可能尚未送达”。多个操作共同依赖的生命周期写在持有状态的类型上。
- **局部注释** 下面的解释能防止维护者把条件改成 `if not result`。多处需要解释同一个旧约定时，再考虑在适配入口统一处理。

```python
# 旧实现正常完成时返回 None，只有显式 False 才阻止发布。
if refresh_index() is False:
    return
publish()
```
