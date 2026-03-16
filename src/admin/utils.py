import os
from datetime import datetime, timedelta, timezone

import docker
from docker.errors import DockerException
from fastapi import HTTPException
from pydantic import BaseModel


class DockerMetrics(BaseModel):
    name: str
    image: str
    version: str
    status: str
    uptime: timedelta
    cpu_usage: str
    mem_usage: str
    net_usage: str


def get_container_info() -> DockerMetrics:
    container_name = os.getenv("CONTAINER_NAME", None)
    if not container_name:
        raise HTTPException(status_code=404, detail="Docker not use")

    try:
        client = docker.from_env()

        container = client.containers.get(container_name)
        attrs = container.attrs

        labels = attrs["Config"].get("Labels", {})
        version = labels.get("version", "Не указана")
        image_tag = container.image.tags[0] if container.image.tags else "unknown"

        started_at = attrs["State"]["StartedAt"]
        start_time = datetime.fromisoformat(started_at.replace("Z", "+00:00"))
        uptime = datetime.now(timezone.utc) - start_time

        stats = container.stats(stream=False)

        mem_usage = stats["memory_stats"].get("usage", 0) / (1024**2)  # в МБ
        cpu_delta = (
            stats["cpu_stats"]["cpu_usage"]["total_usage"]
            - stats["precpu_stats"]["cpu_usage"]["total_usage"]
        )
        system_delta = stats["cpu_stats"].get("system_cpu_usage", 0) - stats[
            "precpu_stats"
        ].get("system_cpu_usage", 0)

        cpu_percent = 0.0
        if system_delta > 0:
            cpu_percent = (
                (cpu_delta / system_delta)
                * len(stats["cpu_stats"]["cpu_usage"].get("percpu_usage", [1]))
                * 100.0
            )

        net_rx = stats["networks"]["eth0"]["rx_bytes"] if "networks" in stats else 0

        return DockerMetrics(
            name=container_name,
            image=image_tag,
            version=version,
            status=attrs["State"]["Status"],
            uptime=uptime,
            cpu_usage=cpu_percent,
            mem_usage=mem_usage,
            net_usage=net_rx,
        )
    except DockerException:
        raise HTTPException(status_code=404, detail="Docker not use")
