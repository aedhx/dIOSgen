import asyncio, json, sys
async def main(expected, ids):
    from pymobiledevice3.usbmux import list_devices
    from pymobiledevice3.lockdown import create_using_usbmux
    from pymobiledevice3.services.installation_proxy import InstallationProxyService
    devices = [d for d in await list_devices() if getattr(d, "connection_type", "USB") == "USB"]
    if len(devices) != 1:
        print(json.dumps({"stop": f"{len(devices)} iPhone branché(s) en USB : il en faut un seul."}), flush=True)
        return
    if not expected:
        print(json.dumps({"stop": "L'iPhone n'a pas été lu : relis-le avant de supprimer."}), flush=True)
        return
    # No pairing here: a phone that does not trust this Mac is refused, never asked to trust it.
    lockdown = await create_using_usbmux(serial=devices[0].serial, connection_type="USB", autopair=False)
    try:
        name = await lockdown.get_value(key="DeviceName")
        if name != expected:
            print(json.dumps({"stop": f"L'iPhone branché s'appelle « {name} », pas « {expected} »."}), flush=True)
            return
        if not getattr(lockdown, "paired", False):
            print(json.dumps({"stop": "Cet iPhone ne fait pas confiance à ce Mac."}), flush=True)
            return
        service = InstallationProxyService(lockdown=lockdown)
        for bid in ids:
            try:
                await service.uninstall(bid)
                print(json.dumps({"id": bid}), flush=True)
            except Exception as exc:
                print(json.dumps({"id": bid, "error": str(exc)[:200] or type(exc).__name__}), flush=True)
    finally:
        closing = getattr(lockdown, "close", None)
        if closing:
            result = closing()
            if asyncio.iscoroutine(result):
                await result
asyncio.run(main(sys.argv[1], sys.argv[2:]))
