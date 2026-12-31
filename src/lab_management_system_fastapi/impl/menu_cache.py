"""菜单/成员资格快照缓存 + saas 菜单树映射 —— lab-springboot MenuSnapshotCache /
MembershipSnapshotCache / SaasMenuMapper 镜像（REQ-2026-002 T-3）。

局限同 springboot（javadoc）：进程内缓存多实例不共享；TTL 30min 后需 refresh 或
重登重新填充。菜单变更生效时延 = min(refresh 周期, TTL)。
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

from lab_management_system_fastapi.impl.saas_client import SaasMenuNode
from lab_management_system_fastapi.models.menu_node import MenuNode
from lab_management_system_fastapi.models.my_tenant import MyTenant

_TTL = timedelta(minutes=30)

# lab 家族在 saas 注册的 appCode（seeds apps.json，AuthService.LAB_APP_CODE 镜像）
# + B 案 en 孪生键（2026-12-29 菜单 i18n 镜像波，正典=lab-nextjs menu-snapshot.ts）
LAB_APP_CODE = "lab-management"
LAB_APP_CODE_EN = "lab-management-en"

# B 案五语补全（2026-12-31，alice-ja 空菜单实付）：saas per-locale 孪生键全集。
# 新语言进家族须三处同批：saas client 注册、本清单、app_code_for_locale。
PER_LOCALE_APP_CODES = [
    "lab-management-tw",
    LAB_APP_CODE_EN,
    "lab-management-ja",
    "lab-management-de",
    "lab-management-es",
]


def app_code_for_locale(locale: str | None) -> str:
    """locale → 快照键（B 案选键，正典=lab-nextjs menu-snapshot.ts）。

    五语补全（2026-12-31，alice-ja 空菜单实付）：saas per-locale client 六语齐全，
    原映射只接了 en 腿 → ja/tw/de/es 用户全空菜单。en/ja/de/es 族（含子标签，大小写
    不敏感）→ 对应 per-locale 孪生键；zh 族拆分 zh-TW → -tw，zh/zh-CN（默认）→
    base；其余（含 None/空串/乱值）→ base。入参吃全标签（"zh-TW"/"ja-JP"），调用方
    勿再截首主子标签。分工：语言租户孪生行管「有没有」（saas 侧数据），
    Accept-Language 头管「取哪份」（本侧选键）——两通道互补，任一侧缺失都是如实空。
    """
    norm = (locale or "").strip().lower()
    if not norm:
        return LAB_APP_CODE
    # zh 族拆分在前：zh-TW → -tw；zh/zh-CN/zh-HK 等其余 → base。
    if norm == "zh-tw" or norm.startswith("zh-tw-"):
        return "lab-management-tw"
    for key in ("en", "ja", "de", "es"):
        if norm == key or norm.startswith(key + "-"):
            return f"lab-management-{key}"
    return LAB_APP_CODE


# group 类型节点缺省 icon（与静态 demo 菜单 icon 风格对齐，SaasMenuMapper 常量镜像）
DEFAULT_GROUP_ICON = "resource"
DEFAULT_PAGE_ICON = "file"


def _now() -> datetime:
    return datetime.now(UTC)


def _sorted_by_sort_order(nodes: list[SaasMenuNode]) -> list[SaasMenuNode]:
    """sortOrder 升序、None 置尾（nullsLast 镜像）。"""
    return sorted(nodes, key=lambda n: (n.sort_order is None, n.sort_order or 0))


def map_saas_menus(roots: list[SaasMenuNode]) -> list[MenuNode]:
    """saas EffectiveMenuNode → lab 契约 MenuNode 递归映射（SaasMenuMapper 镜像）。

    label = title ?? code（saas 名称字段是 title，见 saas_client.SaasMenuNode 注）；
    icon = icon ?? (group→"resource"、page→"file")；子树防御性再排一次。
    """
    return [_map_node(node) for node in _sorted_by_sort_order(roots)]


def _map_node(src: SaasMenuNode) -> MenuNode:
    icon = src.icon
    if not icon:
        icon = DEFAULT_GROUP_ICON if src.type == "group" else DEFAULT_PAGE_ICON
    children = [_map_node(child) for child in _sorted_by_sort_order(src.children)]
    return MenuNode(
        id=src.id,
        label=src.title if src.title else src.code if src.code else src.id,
        path=src.path,
        icon=icon,
        children=children or None,
    )


class MenuSnapshotCache:
    """per-user 双树菜单快照（B 案：Record<appCode, tree>，base + en 孪生键都落；
    快照键缺失 = miss → 503 MENUS_UNAVAILABLE，不跨键 fallback——demo 兜底已删口径）。

    B 案镜像波（2026-12-29，正典=lab-nextjs menu-snapshot.ts）：put 收
    Record<appCode, tree>；saas 侧缺键由调用方如实存空树（as-hit），本类不补键。
    """

    def __init__(self, ttl: timedelta = _TTL) -> None:
        self._ttl = ttl
        self._snapshots: dict[str, tuple[dict[str, list[MenuNode]], datetime]] = {}

    def put(self, user_id: str, menus_by_app_code: dict[str, list[MenuNode]]) -> None:
        self._snapshots[user_id] = (
            {k: list(v) for k, v in menus_by_app_code.items()},
            _now() + self._ttl,
        )

    def get(self, user_id: str | None, app_code: str) -> list[MenuNode] | None:
        if user_id is None:
            return None
        entry = self._snapshots.get(user_id)
        if entry is None:
            return None
        menus_by_app_code, expires_at = entry
        if expires_at < _now():
            del self._snapshots[user_id]
            return None
        return menus_by_app_code.get(app_code)


class MembershipSnapshotCache:
    """per-user saas memberships 快照（me() 对 SSO 用户必读；miss → 401 refresh 自愈）。"""

    def __init__(self, ttl: timedelta = _TTL) -> None:
        self._ttl = ttl
        self._snapshots: dict[str, tuple[list[MyTenant], datetime]] = {}

    def put(self, user_id: str, tenants: list[MyTenant]) -> None:
        self._snapshots[user_id] = (list(tenants), _now() + self._ttl)

    def get(self, user_id: str | None) -> list[MyTenant] | None:
        if user_id is None:
            return None
        entry = self._snapshots.get(user_id)
        if entry is None:
            return None
        tenants, expires_at = entry
        if expires_at < _now():
            del self._snapshots[user_id]
            return None
        return tenants
