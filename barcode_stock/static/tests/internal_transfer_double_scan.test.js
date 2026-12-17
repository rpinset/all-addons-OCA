import {beforeEach, describe, expect, test} from "@odoo/hoot";
import {InternalTransferScreen} from "@barcode_stock/components/internal_transfer_screen/internal_transfer_screen.esm";
import {patchTranslations} from "@web/../tests/web_test_helpers";

const LOTS = [
    {id: 21, name: "SN-0001"},
    {id: 22, name: "SN-0002"},
];

/**
 * An internal transfer screen without mounting it, whose lots for a product
 * arrive only when `resolveLots` is called: the scans made before that are
 * all waiting on the same request, as when a PDA reads a label twice.
 *
 * @returns {Object} the screen, its notifications and `resolveLots`
 */
function transferScreen() {
    const screen = Object.create(InternalTransferScreen.prototype);
    screen.state = {lines: []};
    screen.lotsCache = new Map();
    const notifications = [];
    screen.notification = {add: (message) => notifications.push(String(message))};
    let resolveLots = null;
    const lots = new Promise((resolve) => {
        resolveLots = resolve;
    });
    screen.fetchLots = () => lots;
    return {screen, notifications, resolveLots: () => resolveLots(LOTS)};
}

/**
 * Scan `times` times without waiting for any scan to finish, then let the
 * lots arrive and wait for them all.
 */
async function scanAtOnce({screen, resolveLots}, product, lot, times = 2) {
    const scans = [];
    for (let i = 0; i < times; i++) {
        scans.push(screen.addLine(product, lot?.id || null, lot?.name || null, 1));
    }
    resolveLots();
    await Promise.all(scans);
}

describe("BarcodeStock", () => {
    beforeEach(() => patchTranslations());

    test("a serial scanned twice at once lands on a single line", async () => {
        const transfer = transferScreen();
        const product = {id: 7, name: "Drill", tracking: "serial"};
        await scanAtOnce(transfer, product, LOTS[0]);
        expect(transfer.screen.state.lines).toHaveLength(1);
        expect(transfer.screen.state.lines[0]).toMatchObject({
            product_id: 7,
            lot_id: 21,
            qty: 1,
        });
        expect(transfer.notifications).toEqual([
            "Serial number SN-0001 is already in this transfer.",
        ]);
        // Another serial of the same product still gets its own line.
        await transfer.screen.addLine(product, LOTS[1].id, LOTS[1].name, 1);
        const serials = transfer.screen.state.lines.map((line) => line.lot_id);
        expect(serials).toEqual([21, 22]);
    });

    test("a lot scanned twice at once adds up on a single line", async () => {
        const transfer = transferScreen();
        const product = {id: 7, name: "Flour", tracking: "lot"};
        await scanAtOnce(transfer, product, LOTS[0]);
        expect(transfer.screen.state.lines).toHaveLength(1);
        expect(transfer.screen.state.lines[0]).toMatchObject({
            product_id: 7,
            lot_id: 21,
            qty: 2,
        });
        expect(transfer.screen.state.lines[0].lots).toEqual(LOTS);
        expect(transfer.notifications).toEqual([]);
    });
});
