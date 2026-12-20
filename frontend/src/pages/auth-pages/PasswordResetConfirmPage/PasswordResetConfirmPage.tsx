import React, { useState } from "react";
import { Link } from "react-router-dom";
import {
    HiOutlineLockClosed,
    HiOutlineEye,
    HiOutlineEyeSlash,
    HiOutlineCheckCircle,
} from "react-icons/hi2";

function PasswordResetConfirmPage() {
    // Form input state for new password
    const [formData, setFormData] = useState({
        new_password: "",
    });

    // Password visibility toggle state
    const [showPassword, setShowPassword] = useState(false);

    // Success submission state placeholder
    const [isSubmitted, setIsSubmitted] = useState(false);

    // Handle standard input changes
    const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const { name, value } = e.target;
        setFormData((prev) => ({
            ...prev,
            [name]: value,
        }));
    };

    // Toggle password visibility
    const handleTogglePassword = () => {
        setShowPassword((prev) => !prev);
    };

    // Handle form submission
    const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
        e.preventDefault();
        // Password reset confirmation submission logic placeholder
        console.log(
            "Password reset confirm submitted with new password:",
            formData.new_password,
        );
        setIsSubmitted(true);
    };

    return (
        <div className="font-DanaRegular flex min-h-screen w-full items-center justify-center bg-slate-50 p-4 text-slate-800 selection:bg-amber-500/20 selection:text-amber-700 sm:p-6">
            {/* ------------------------------------------------------------------ */}
            {/* Background Soft Glow Blobs (Static, Consistent with Auth layout)  */}
            {/* ------------------------------------------------------------------ */}
            <div className="pointer-events-none absolute top-0 right-1/4 h-95 w-95 rounded-full bg-amber-400/15 blur-[120px]" />
            <div className="pointer-events-none absolute bottom-0 left-1/4 h-95 w-95 rounded-full bg-orange-500/10 blur-[120px]" />

            {/* ------------------------------------------------------------------ */}
            {/* Central Reset Password Confirm Card (Glassmorphic)                 */}
            {/* ------------------------------------------------------------------ */}
            <div className="relative z-10 mx-auto w-full max-w-md rounded-3xl border border-slate-200/90 bg-white/80 p-6 shadow-[0_20px_50px_rgba(0,0,0,0.06)] backdrop-blur-xl sm:p-9">
                {/* Header Section */}
                <div className="mb-7 border-b border-slate-100 pb-4 text-center sm:text-right">
                    <h1 className="font-MorabbaBold text-2xl font-bold tracking-wide text-slate-900 sm:text-3xl">
                        تنظیم رمز عبور جدید
                    </h1>
                    <p className="font-IRANYekanXMedium mt-1.5 text-sm text-slate-500">
                        لطفاً رمز عبور جدید خود را وارد نمایید.
                    </p>
                </div>

                {!isSubmitted ? (
                    /* Form Section */
                    <form onSubmit={handleSubmit} className="space-y-5">
                        {/* New Password - Required */}
                        <div className="space-y-1.5">
                            <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                                رمز عبور جدید{" "}
                                <span className="text-rose-500">*</span>
                            </label>
                            <div className="relative">
                                <span className="pointer-events-none absolute inset-y-0 right-0 flex items-center pr-3.5 text-slate-400">
                                    <HiOutlineLockClosed className="h-5 w-5" />
                                </span>
                                <input
                                    type={showPassword ? "text" : "password"}
                                    name="new_password"
                                    value={formData.new_password}
                                    onChange={handleInputChange}
                                    required
                                    placeholder="••••••••"
                                    className="font-DanaMedium w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-11 text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/20 focus:outline-none"
                                />
                                {/* Show/Hide Password Button */}
                                <button
                                    type="button"
                                    onClick={handleTogglePassword}
                                    aria-label={
                                        showPassword
                                            ? "مخفی‌سازی رمز عبور"
                                            : "GAPGPTMASKTOKENefv89z048onX0X"
                                    }
                                    className="absolute inset-y-0 left-0 flex items-center pl-3.5 text-slate-400 transition-colors hover:text-slate-600 focus:outline-none"
                                >
                                    {showPassword ? (
                                        <HiOutlineEyeSlash className="h-5 w-5" />
                                    ) : (
                                        <HiOutlineEye className="h-5 w-5" />
                                    )}
                                </button>
                            </div>
                            <p className="font-IRANYekanXMedium mt-1 text-xs text-slate-400">
                                رمز عبور باید حداقل ۸ کاراکتر و شامل حروف و
                                اعداد باشد.
                            </p>
                        </div>

                        {/* Submit Button */}
                        <div className="pt-3">
                            <button
                                type="submit"
                                className="font-IRANYekanXMedium w-full rounded-xl bg-linear-to-r from-amber-500 to-orange-600 py-3.5 text-sm font-bold text-white shadow-lg shadow-amber-500/20 transition-all hover:opacity-95 hover:shadow-amber-500/30 active:scale-[0.99] sm:text-base"
                            >
                                تغییر و ذخیره رمز عبور
                            </button>
                        </div>
                    </form>
                ) : (
                    /* Success Message State */
                    <div className="space-y-4 py-6 text-center">
                        <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-full bg-emerald-100 text-2xl text-emerald-600">
                            <HiOutlineCheckCircle className="h-8 w-8" />
                        </div>
                        <h2 className="font-MorabbaBold text-xl font-bold text-slate-900">
                            رمز عبور با موفقیت تغییر کرد
                        </h2>
                        <p className="font-IRANYekanXMedium text-xs leading-relaxed text-slate-500 sm:text-sm">
                            رمز عبور شما با موفقیت به‌روزرسانی شد. اکنون
                            می‌توانید با رمز عبور جدید خود وارد حساب کاربری
                            شوید.
                        </p>
                        <div className="pt-3">
                            <Link
                                to="/auth/login"
                                className="font-IRANYekanXMedium inline-block w-full rounded-xl bg-slate-900 py-3 text-center text-sm font-bold text-white shadow-md transition-all hover:bg-slate-800"
                            >
                                ورود به حساب کاربری
                            </Link>
                        </div>
                    </div>
                )}

                {/* Footer Hint */}
                <div className="font-IRANYekanXMedium mt-7 border-t border-slate-100 pt-5 text-center text-xs text-slate-400">
                    <span>کتابخانه آنلاین • امن و سریع</span>
                </div>
            </div>
        </div>
    );
}
export default PasswordResetConfirmPage;
