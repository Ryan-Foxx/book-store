import React, { useState } from "react";
import { Link } from "react-router-dom";
import { HiOutlineEnvelope, HiOutlineArrowRight } from "react-icons/hi2";

function ResetUsernamePage() {
    // Form input state for email address
    const [formData, setFormData] = useState({
        email: "",
    });

    // Submission success state feedback placeholder
    const [isSubmitted, setIsSubmitted] = useState(false);

    // Handle standard input changes
    const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const { name, value } = e.target;
        setFormData((prev) => ({
            ...prev,
            [name]: value,
        }));
    };

    // Handle form submission
    const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
        e.preventDefault();
        // Username reset request submission logic placeholder
        console.log(
            "Username reset request submitted for email:",
            formData.email,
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
            {/* Central Reset Username Card (Glassmorphic)                         */}
            {/* ------------------------------------------------------------------ */}
            <div className="relative z-10 mx-auto w-full max-w-md rounded-3xl border border-slate-200/90 bg-white/80 p-6 shadow-[0_20px_50px_rgba(0,0,0,0.06)] backdrop-blur-xl sm:p-9">
                {/* Header Section */}
                <div className="mb-7 border-b border-slate-100 pb-4 text-center sm:text-right">
                    <h1 className="font-MorabbaBold text-2xl font-bold tracking-wide text-slate-900 sm:text-3xl">
                        بازیابی نام کاربری
                    </h1>
                    <p className="font-IRANYekanXMedium mt-1.5 text-sm text-slate-500">
                        ایمیل خود را وارد کنید تا نام کاربری ثبت‌شده برای شما
                        ارسال شود.
                    </p>
                </div>

                {!isSubmitted ? (
                    /* Form Section */
                    <form onSubmit={handleSubmit} className="space-y-5">
                        {/* Email Address - Required */}
                        <div className="space-y-1.5">
                            <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                                ایمیل <span className="text-rose-500">*</span>
                            </label>
                            <div className="relative">
                                <span className="pointer-events-none absolute inset-y-0 right-0 flex items-center pr-3.5 text-slate-400">
                                    <HiOutlineEnvelope className="h-5 w-5" />
                                </span>
                                <input
                                    type="email"
                                    name="email"
                                    value={formData.email}
                                    onChange={handleInputChange}
                                    required
                                    placeholder="example@site.com"
                                    className="font-DanaMedium ltr w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-4 text-right text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/25 focus:outline-none"
                                />
                            </div>
                        </div>

                        {/* Submit Button */}
                        <div className="pt-2">
                            <button
                                type="submit"
                                className="font-IRANYekanXMedium w-full rounded-xl bg-linear-to-r from-amber-500 to-orange-600 py-3.5 text-sm font-bold text-white shadow-lg shadow-amber-500/20 transition-all hover:opacity-95 hover:shadow-amber-500/30 active:scale-[0.99] sm:text-base"
                            >
                                ارسال نام کاربری
                            </button>
                        </div>
                    </form>
                ) : (
                    /* Success Message State */
                    <div className="space-y-4 py-4 text-center">
                        <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-emerald-100 text-xl font-bold text-emerald-600">
                            ✓
                        </div>
                        <h2 className="font-MorabbaBold text-lg font-bold text-slate-900">
                            درخواست با موفقیت ثبت شد
                        </h2>
                        <p className="font-IRANYekanXMedium text-xs leading-relaxed text-slate-500 sm:text-sm">
                            اگر این ایمیل در سامانه ثبت شده باشد، نام کاربری شما
                            به{" "}
                            <span className="ltr inline-block font-semibold text-slate-700">
                                {formData.email}
                            </span>{" "}
                            ارسال خواهد شد.
                        </p>
                    </div>
                )}

                {/* Footer Back to Login Link */}
                <div className="mt-7 border-t border-slate-100 pt-5 text-center">
                    <Link
                        to="/auth/login"
                        className="font-IRANYekanXMedium inline-flex items-center gap-2 text-xs font-semibold text-slate-600 transition-colors hover:text-amber-600 sm:text-sm"
                    >
                        <HiOutlineArrowRight className="h-4 w-4" />
                        <span>بازگشت به صفحه ورود</span>
                    </Link>
                </div>
            </div>
        </div>
    );
}
export default ResetUsernamePage;
