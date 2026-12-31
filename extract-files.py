#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2025 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)


namespace_imports = [
    'device/samsung/o1q',
    'hardware/qcom-caf/sm8350',
    'hardware/qcom-caf/wlan',
    'hardware/samsung',
    'vendor/qcom/opensource/dataservices',
    'vendor/qcom/opensource/display',
]

lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
}

blob_fixups: blob_fixups_user_type = {
    'vendor/lib64/libsec-ril.so': blob_fixup()
        .binary_regex_replace(b'ril.dds.call.ongoing', b'vendor.calls.slot_id'),
    ('vendor/lib64/hw/gatekeeper.mdfpp.so', 'vendor/lib64/libkeymaster_helper.so', 'vendor/lib64/libskeymaster4device.so'): blob_fixup()
        .replace_needed('libcrypto.so', 'libcrypto-v33.so'),
    ('vendor/lib/libdpps.so', 'vendor/lib64/libdpps.so', 'vendor/lib/libsnapdragoncolor-manager.so', 'vendor/lib64/libsnapdragoncolor-manager.so'): blob_fixup()
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so'),
    ('vendor/lib/libwvhidl.so', 'vendor/lib/mediadrm/libwvdrmengine.so'): blob_fixup()
        .add_needed('libcrypto_shim.so'),
    ('vendor/lib/unihal_main.so', 'vendor/lib64/unihal_main.so'): blob_fixup()
        .add_needed('libui_shim.so'),
    ('vendor/etc/init/nxp.android.hardware.nfc@1.2-service.rc', 'vendor/etc/init/vendor.samsung.hardware.wifi@2.0-service.rc'): blob_fixup()
        .regex_replace(r'[ ]*interface vendor\.samsung\.[^\n]*\n', ''),
    # Blob's DT_SONAME is libfidoauthnr_arm64.so, but it is installed as
    # libfidoauthnr_v2.so. Nothing references the original SONAME, so align it
    # with the file name to satisfy check_elf_file.
    'vendor/lib64/libfidoauthnr_v2.so': blob_fixup()
        .fix_soname(),
    # Shorten the hard-coded 4s restore delay before Hermes reads the
    # hardware-backed HVR credential (index 11) to 0.2s so it completes
    # before FingerprintService starts enumerating templates.
    'vendor/bin/hermesd': blob_fixup()
        .binary_regex_replace(
            bytes.fromhex('0400000000000000000000000000000001'),
            bytes.fromhex('000000000000000000c2eb0b0000000001'),
        ),
}  # fmt: skip

module = ExtractUtilsModule(
    'o1q',
    'samsung',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
