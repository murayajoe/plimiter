/** @odoo-module **/
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { patch } from "@web/core/utils/patch";
import { _t } from "@web/core/l10n/translation";
import { OrderReceipt } from "@point_of_sale/app/screens/receipt_screen/receipt/order_receipt";
import { ConfirmationDialog } from "@web/core/confirmation_dialog/confirmation_dialog";

patch(PosStore.prototype, {
    async printReceipt({
        basic = false,
        order = this.getOrder(),
    } = {}) {
        const isBillPrint =
            this.config.module_pos_restaurant &&
            !order.finalized &&
            !order.is_paid;

        let maxPrint = 0;
        let currentCount = 0;
        let shouldApplyLimiter = true;
        let printCounterField = "nb_print";
        let dialogTitle = _t("Print Limit Reached");
        let dialogBody = _t("Print Limit is reached to the Maximum Allowed number");

        /* =========================
         * BILL PRINT (Restaurant)
         * ========================= */
        if (isBillPrint) {
            shouldApplyLimiter = this.config.enable_receipt_limiter_restaurant;
            if (shouldApplyLimiter) {
                maxPrint = this.config.pos_bill_limiter || 0;
                currentCount = order.nb_bill_print || 0;
                printCounterField = "nb_bill_print";
                dialogTitle = _t("Bill Print Limit Reached");
                dialogBody = _t(
                    "Bill Print Limit is reached to the Maximum Allowed number"
                );
            }
        }
        /* =========================
         * RECEIPT PRINT (After Pay)
         * ========================= */
        else {
            maxPrint = this.config.pos_receipt_limiter || 0;
            currentCount = order.nb_print || 0;
            printCounterField = "nb_print";
            const isRestaurantMode = this.config.module_pos_restaurant;
            shouldApplyLimiter = !isRestaurantMode || this.config.enable_receipt_limiter_restaurant;
        }

        /* =========================
         * LIMIT CHECK
         * ========================= */
        if (shouldApplyLimiter && maxPrint > 0 && currentCount >= maxPrint) {
            this.dialog.add(ConfirmationDialog, {
                title: dialogTitle,
                body: dialogBody,
                confirmLabel: _t("OK"),
            });
            return false;
        }

        /* =========================
         * ACTUAL PRINT
         * ========================= */
        const result = await this.printer.print(
            OrderReceipt,
            { order, basic_receipt: basic },
            this.printOptions
        );
        if (result && shouldApplyLimiter) {
            const newCount = currentCount + 1;
            order[printCounterField] = newCount;
            if (typeof order.id === "number") {
                await this.data.write(
                    "pos.order",
                    [order.id],
                    { [printCounterField]: newCount }
                );
            }
        }
        return result;
    },
});

patch(PosStore.prototype, {
    async printBill(order = this.getOrder()) {
        return await this.printReceipt({
            order,
            basic: true,
        });
    },
});











