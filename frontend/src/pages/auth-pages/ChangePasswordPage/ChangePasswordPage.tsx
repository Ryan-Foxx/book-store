import React, { useState } from "react";
import {
    HiOutlineLockClosed,
    HiOutlineKey,
    HiOutlineEye,
    HiOutlineEyeSlash,
} from "react-icons/hi2";

function ChangePasswordPage() {
    // Form input state for current and new password
    const [formData, setFormData] = useState({
        current_password: "",
        new_password: "",
    });

    // Password visibility toggle states
    const [showCurrentPassword, setShowCurrentPassword] = useState(false);
    const [showNewPassword, setShowNewPassword] = useState(false);

    // Handle standard input changes
    const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const { name, value } = e.target;
        setFormData((prev) => ({
            ...prev,
            [name]: value,
        }));
    };

    // Toggle current password visibility
    const handleToggleCurrentPassword = () => {
        setShowCurrentPassword((prev) => !prev);
    };

    // Toggle new password visibility
    const handleToggleNewPassword = () => {
        setShowNewPassword((prev) => !prev);
    };

    // Handle form submission
    const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
        e.preventDefault();
        // Password change submission logic placeholder
        console.log("Change password data submitted:", formData);
    };

    return (
        <div className="font-DanaRegular flex min-h-screen w-full items-center justify-center bg-slate-50 p-4 text-slate-800 selection:bg-amber-500/20 selection:text-amber-700 sm:p-6">
            {/* ------------------------------------------------------------------ */}
            {/* Background Soft Glow Blobs (Static, Consistent with Auth layout)  */}
            {/* ------------------------------------------------------------------ */}
            <div className="pointer-events-none absolute top-0 left-1/4 h-95 w-95 rounded-full bg-amber-400/15 blur-[120px]" />
            <div className="pointer-events-none absolute right-1/4 bottom-0 h-95 w-95 rounded-full bg-orange-500/10 blur-[120px]" />

            {/* ------------------------------------------------------------------ */}
            {/* Central Change Password Card (Glassmorphic)                        */}
            {/* ------------------------------------------------------------------ */}
            <div className="relative z-10 mx-auto w-full max-w-md rounded-3xl border border-slate-200/90 bg-white/80 p-6 shadow-[0_20px_50px_rgba(0,0,0,0.06)] backdrop-blur-xl sm:p-9">
                {/* Header Section */}
                <div className="mb-7 border-b border-slate-100 pb-4 text-center sm:text-right">
                    <h1 className="font-MorabbaBold text-2xl font-bold tracking-wide text-slate-900 sm:text-3xl">
                        تغییر رمز عبور
                    </h1>
                    <p className="font-IRANYekanXMedium mt-1.5 text-sm text-slate-500">
                        برای امنیت حساب کاربری، رمز عبور خود را به‌روزرسانی
                        کنید.
                    </p>
                </div>

                {/* Form Section */}
                <form onSubmit={handleSubmit} className="space-y-5">
                    {/* Current Password - Required */}
                    <div className="space-y-1.5">
                        <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                            رمز عبور فعلی{" "}
                            <span className="text-rose-500">*</span>
                        </label>
                        <div className="relative">
                            <span className="pointer-events-none absolute inset-y-0 right-0 flex items-center pr-3.5 text-slate-400">
                                <HiOutlineLockClosed className="h-5 w-5" />
                            </span>
                            <input
                                type={showCurrentPassword ? "text" : "password"}
                                name="current_password"
                                value={formData.current_password}
                                onChange={handleInputChange}
                                required
                                placeholder="••••••••"
                                className="font-DanaMedium w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-11 text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/20 focus:outline-none"
                            />
                            {/* Show/Hide Current Password Button */}
                            <button
                                type="button"
                                onClick={handleToggleCurrentPassword}
                                aria-label={
                                    showCurrentPassword
                                        ? "مخفی‌سازی رمز عبور فعلی"
                                        : "نمایش رمز عبور فعلی"
                                }
                                className="absolute inset-y-0 left-0 flex items-center pl-3.5 text-slate-400 transition-colors hover:text-slate-600 focus:outline-none"
                            >
                                {showCurrentPassword ? (
                                    <HiOutlineEyeSlash className="h-5 w-5" />
                                ) : (
                                    <HiOutlineEye className="h-5 w-5" />
                                )}
                            </button>
                        </div>
                    </div>

                    {/* New Password - Required */}
                    <div className="space-y-1.5">
                        <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                            رمز عبور جدید{" "}
                            <span className="text-rose-500">*</span>
                        </label>
                        <div className="relative">
                            <span className="pointer-events-none absolute inset-y-0 right-0 flex items-center pr-3.5 text-slate-400">
                                <HiOutlineKey className="h-5 w-5" />
                            </span>
                            <input
                                type={showNewPassword ? "text" : "password"}
                                name="new_password"
                                value={formData.new_password}
                                onChange={handleInputChange}
                                required
                                placeholder="••••••••"
                                className="font-DanaMedium w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-11 text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/20 focus:outline-none"
                            />
                            {/* Show/Hide New Password Button */}
                            <button
                                type="button"
                                onClick={handleToggleNewPassword}
                                aria-label={
                                    showNewPassword
                                        ? "مخفی‌سازی رمز عبور جدید"
                                        : "نمایش رمز عبور جدید"
                                }
                                className="absolute inset-y-0 left-0 flex items-center pl-3.5 text-slate-400 transition-colors hover:text-slate-600 focus:outline-none"
                            >
                                {showNewPassword ? (
                                    <HiOutlineEyeSlash className="h-5 w-5" />
                                ) : (
                                    <HiOutlineEye className="h-5 w-5" />
                                )}
                            </button>
                        </div>
                        <p className="font-IRANYekanXMedium mt-1 text-xs text-slate-400">
                            رمز عبور باید حداقل ۸ کاراکتر شامل حروف و اعداد
                            باشد.
                        </p>
                    </div>

                    {/* Submit Button */}
                    <div className="pt-3">
                        <button
                            type="submit"
                            className="font-IRANYekanXMedium w-full rounded-xl bg-linear-to-r from-amber-500 to-orange-600 py-3.5 text-sm font-bold text-white shadow-lg shadow-amber-500/20 transition-all hover:opacity-95 hover:shadow-amber-500/30 active:scale-[0.99] sm:text-base"
                        >
                            به‌روزرسانی رمز عبور
                        </button>
                    </div>
                </form>

                {/* Footer Hint */}
                <div className="font-IRANYekanXMedium mt-6 border-t border-slate-100 pt-5 text-center text-xs text-slate-400">
                    <span>امنیت حساب کاربری کتابخانه آنلاین</span>
                </div>
            </div>
        </div>
    );
}
export default ChangePasswordPage;
