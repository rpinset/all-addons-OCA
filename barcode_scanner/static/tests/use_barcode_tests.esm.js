/** @odoo-module **/
/* global QUnit */

import {Component, useState, xml} from "@odoo/owl";
import {getFixture, mount, nextTick} from "@web/../tests/helpers/utils";
import {barcodeService} from "@barcode_scanner/js/barcode.esm";
import {makeTestEnv} from "@web/../tests/helpers/mock_env";
import {registerCleanup} from "@web/../tests/helpers/cleanup";
import {registry} from "@web/core/registry";
import {useBarcode} from "@barcode_scanner/js/hooks/use_barcode.esm";

const serviceRegistry = registry.category("services");

class Reader extends Component {
    static template = xml`<div class="o-reader"/>`;
    static props = {onScan: Function};

    setup() {
        useBarcode((ev) => this.props.onScan(ev.detail.barcode));
    }
}

class Screen extends Component {
    static template = xml`<Reader t-if="state.reading" onScan="props.onScan"/>`;
    static components = {Reader};
    static props = {onScan: Function};

    setup() {
        this.state = useState({reading: true});
    }
}

QUnit.module("BarcodeScanner", ({beforeEach}) => {
    beforeEach(() => {
        serviceRegistry.add("barcodeScannerBarcode", barcodeService);
    });

    QUnit.test(
        "the components reading scans are counted while mounted",
        async (assert) => {
            const scanned = [];
            const env = await makeTestEnv();
            registerCleanup(() => env.services.barcodeScannerBarcode.destroy());
            const screen = await mount(Screen, getFixture(), {
                env,
                props: {onScan: (barcode) => scanned.push(barcode)},
            });
            const barcode = env.services.barcodeScannerBarcode;

            assert.strictEqual(barcode.readers.count, 1);
            barcode.bus.trigger("barcode_scanned", {barcode: "9501101020917"});
            assert.deepEqual(scanned, ["9501101020917"]);

            screen.state.reading = false;
            await nextTick();
            assert.strictEqual(barcode.readers.count, 0);
            barcode.bus.trigger("barcode_scanned", {barcode: "9501101020917"});
            assert.deepEqual(scanned, ["9501101020917"]);
        }
    );
});
