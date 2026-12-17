import {Component, xml} from "@odoo/owl";
import {animationFrame, click, edit, press} from "@odoo/hoot-dom";
import {describe, expect, test} from "@odoo/hoot";
import {mountWithCleanup, serverState} from "@web/../tests/web_test_helpers";
import {DebugWidget} from "@barcode_scanner/components/debug_widget/debug_widget.esm";
import {useBarcode} from "@barcode_scanner/hooks/use_barcode.esm";

class Screen extends Component {
    static template = xml`<div class="o-screen"/><DebugWidget/>`;
    static components = {DebugWidget};
    static props = {onScan: Function};
    setup() {
        useBarcode((ev) => this.props.onScan(ev.detail));
    }
}

describe("BarcodeScanner", () => {
    test("the debug widget is hidden outside debug mode", async () => {
        const scans = [];
        await mountWithCleanup(Screen, {props: {onScan: (scan) => scans.push(scan)}});

        expect(".o-screen").toHaveCount(1);
        expect(".barcode-debug-widget").toHaveCount(0);
    });

    test("the debug widget scans the typed barcode with source debug", async () => {
        serverState.debug = "1";
        const scans = [];
        await mountWithCleanup(Screen, {props: {onScan: (scan) => scans.push(scan)}});

        expect(".barcode-debug-widget").toHaveCount(1);
        expect(".barcode-debug-widget__panel").toHaveCount(0);

        await click(".barcode-debug-widget__fab");
        await animationFrame();
        await click(".barcode-debug-widget__panel input");
        await edit("9501101020917");
        await press("Enter");
        await animationFrame();

        expect(scans).toHaveLength(1);
        expect(scans[0].barcode).toBe("9501101020917");
        expect(scans[0].source).toBe("debug");
    });
});
